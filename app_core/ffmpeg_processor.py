import subprocess
import os
import sys
import tempfile
import re
import imageio_ffmpeg
from PyQt5.QtCore import QThread, pyqtSignal

class FFmpegWorker(QThread):
    progress = pyqtSignal(str)
    percentage = pyqtSignal(int)
    finished = pyqtSignal(bool, str)

    def __init__(self, command, total_duration=None):
        super().__init__()
        self.command = command
        self.process = None
        self.total_duration = total_duration
        self._is_running = True

    def _parse_time_to_secs(self, time_str):
        import re
        try:
            parts = time_str.split(':')
            if len(parts) == 3:
                h, m, s = parts
                return int(h) * 3600 + int(m) * 60 + float(s)
        except:
            pass
        return 0

    def run(self):
        import re
        try:
            self.process = subprocess.Popen(
                self.command,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                creationflags=(subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS) if os.name == 'nt' else 0
            )

            duration_regex = re.compile(r"Duration: (\d{2}:\d{2}:\d{2}\.\d+)")
            time_regex = re.compile(r"time=(\d{2}:\d{2}:\d{2}\.\d+)")
            error_log = []

            for line in self.process.stdout:
                line_stripped = line.strip()
                self.progress.emit(line_stripped)
                
                error_log.append(line_stripped)
                if len(error_log) > 15:
                    error_log.pop(0)

                if not self.total_duration:
                    dur_match = duration_regex.search(line_stripped)
                    if dur_match:
                        self.total_duration = self._parse_time_to_secs(dur_match.group(1))

                if self.total_duration:
                    time_match = time_regex.search(line_stripped)
                    if time_match:
                        current_time = self._parse_time_to_secs(time_match.group(1))
                        percent = int((current_time / self.total_duration) * 100)
                        self.percentage.emit(min(percent, 100))

            self.process.wait()
            
            if self.process.returncode == 0:
                self.percentage.emit(100)
                self.finished.emit(True, "Proceso completado exitosamente.")
            else:
                if not self._is_running:
                    self.finished.emit(False, "Proceso cancelado por el usuario.")
                else:
                    error_context = "\n".join(error_log[-8:])
                    self.finished.emit(False, f"Error en procesamiento (CÃ³digo: {self.process.returncode}).\nDetalle de FFmpeg:\n{error_context}")
                
        except Exception as e:
            if not self._is_running:
                self.finished.emit(False, "Proceso cancelado por el usuario.")
            else:
                self.finished.emit(False, f"Error inesperado: {str(e)}")

    def stop(self):
        self._is_running = False
        if self.process:
            self.process.terminate()

class SequenceWorker(QThread):
    progress = pyqtSignal(int)
    log = pyqtSignal(str)
    finished = pyqtSignal(bool, str)

    def __init__(self, input_items, output_file, image_duration=5):
        super().__init__()
        self.input_items = input_items
        self.output_file = output_file
        self.image_duration = image_duration
        self.process = None
        self._is_running = True

    def run(self):
        try:
            total_items = len(self.input_items)
            temp_dir = tempfile.mkdtemp()
            temp_ts_files = []

            for i, item in enumerate(self.input_items):
                if not self._is_running:
                    break
                
                self.log.emit(f"\nProcesando elemento {i+1} de {total_items}: {os.path.basename(item)}")
                
                # Determine type
                ext = os.path.splitext(item)[1].lower()
                is_image = ext in ['.png', '.jpg', '.jpeg', '.bmp']
                
                temp_ts_path = self.output_file if total_items == 1 else os.path.join(temp_dir, f"segment_{i:04d}.ts")
                
                # ResoluciÃ³n de FFmpeg robusta para PyInstaller (Multiplataforma)
                if getattr(sys, 'frozen', False):
                    ext = ".exe" if os.name == 'nt' else ""
                    ffmpeg_exe = os.path.join(sys._MEIPASS, f"ffmpeg{ext}")
                else:
                    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
                
                if is_image:
                    self.log.emit("-> Estandarizando imagen...")
                    scaled_img_paths = MediaProcessor.prepare_images_for_carousel([item], temp_dir)
                    if not scaled_img_paths:
                        raise ValueError(f"No se pudo estandarizar la imagen: {item}")
                    scaled_img = scaled_img_paths[0]
                    
                    self.log.emit("-> Generando segmento de vÃ­deo (con audio silencioso)...")
                    command = [
                        ffmpeg_exe, "-y",
                        "-loop", "1", "-i", scaled_img,
                        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(self.image_duration),
                        "-vf", "fps=30,format=yuv420p",
                        "-aspect", "16:9",
                        "-map", "0:v:0", "-map", "1:a:0",
                        "-c:v", "libx264", "-profile:v", "main", "-level", "4.0",
                        "-g", "30", "-keyint_min", "30", "-bsf:v", "h264_mp4toannexb",
                        "-b:v", "8000k", "-minrate", "8000k", "-maxrate", "8000k", "-bufsize", "8000k", "-nal-hrd", "cbr",
                        "-c:a", "mp2", "-b:a", "256k", "-ar", "48000", "-ac", "2",
                        "-f", "mpegts", "-muxrate", "10M", "-mpegts_flags", "resend_headers",
                        temp_ts_path
                    ]
                else:
                    # Detectar si el vÃ­deo tiene pista de audio
                    has_audio = False
                    try:
                        # ResoluciÃ³n de FFmpeg robusta para PyInstaller
                        if getattr(sys, 'frozen', False):
                            ext = ".exe" if os.name == 'nt' else ""
                            ffmpeg_exe_probe = os.path.join(sys._MEIPASS, f"ffmpeg{ext}")
                        else:
                            ffmpeg_exe_probe = imageio_ffmpeg.get_ffmpeg_exe()
                            
                        probe_cmd = [ffmpeg_exe_probe, "-hide_banner", "-i", item]
                        probe = subprocess.run(probe_cmd, stderr=subprocess.PIPE, universal_newlines=True, creationflags=(subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS) if os.name == 'nt' else 0)
                        if "Audio:" in probe.stderr:
                            has_audio = True
                    except:
                        pass # En caso de fallo asumimos sin audio para inyectar silencio por seguridad
                        
                    self.log.emit("-> Transcodificando vÃ­deo...")
                    
                    if has_audio:
                        command = MediaProcessor.get_convert_command(item, temp_ts_path)
                    else:
                        command = MediaProcessor.get_convert_command_with_silent_audio(item, temp_ts_path)
                
                self.process = subprocess.Popen(
                    command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                    universal_newlines=True,
                    creationflags=(subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS) if os.name == 'nt' else 0
                )
                
                def parse_time(time_str):
                    try:
                        parts = time_str.split(':')
                        if len(parts) == 3:
                            h, m, s = parts
                            return int(h) * 3600 + int(m) * 60 + float(s)
                    except:
                        pass
                    return 0

                duration_regex = re.compile(r"Duration: (\d{2}:\d{2}:\d{2}\.\d+)")
                time_regex = re.compile(r"time=(\d{2}:\d{2}:\d{2}\.\d+)")
                item_duration = self.image_duration if is_image else 0
                
                for line in self.process.stdout:
                    line_stripped = line.strip()
                    if not item_duration:
                        dur_match = duration_regex.search(line_stripped)
                        if dur_match:
                            item_duration = parse_time(dur_match.group(1))
                            
                    if item_duration:
                        time_match = time_regex.search(line_stripped)
                        if time_match:
                            current_time = parse_time(time_match.group(1))
                            item_percent = current_time / item_duration
                            item_percent = min(max(item_percent, 0.0), 1.0)
                            
                            if total_items == 1:
                                self.progress.emit(int(item_percent * 100))
                            else:
                                base_progress = (i / (total_items + 1)) * 100
                                added_progress = (item_percent * 100) / (total_items + 1)
                                self.progress.emit(int(base_progress + added_progress))

                self.process.wait()
                
                if self.process.returncode != 0:
                    raise RuntimeError(f"FFmpeg fallÃ³ al procesar el archivo {item}")
                    
                temp_ts_files.append(temp_ts_path)
                
                # Update progress at end of item
                if total_items == 1:
                    self.progress.emit(100)
                else:
                    base_progress = int(((i + 1) / (total_items + 1)) * 100)
                    self.progress.emit(base_progress)

            if not self._is_running:
                self.finished.emit(False, "Proceso cancelado por el usuario.")
                return

            if total_items > 1:
                self.log.emit("\nUniendo todos los segmentos en el archivo final...")
                concat_txt_path = os.path.join(temp_dir, "concat.txt")
                with open(concat_txt_path, 'w', encoding='utf-8') as f:
                    for ts_file in temp_ts_files:
                        safe_path = ts_file.replace('\\', '/')
                        f.write(f"file '{safe_path}'\n")
                
                concat_cmd = [
                    ffmpeg_exe, "-y",
                    "-f", "concat", "-safe", "0", "-i", concat_txt_path,
                    "-c", "copy",
                    "-f", "mpegts", "-muxrate", "10M", "-mpegts_flags", "resend_headers",
                    self.output_file
                ]
                
                self.process = subprocess.Popen(
                    concat_cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                    universal_newlines=True,
                    creationflags=(subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS) if os.name == 'nt' else 0
                )
                for line in self.process.stdout:
                    pass
                self.process.wait()
                
                if self.process.returncode != 0:
                    raise RuntimeError("FFmpeg fallÃ³ al unir los segmentos.")
                    
                self.progress.emit(100)
                
            self.finished.emit(True, "Secuencia completada con Ã©xito.")

        except Exception as e:
            if not self._is_running:
                self.finished.emit(False, "Proceso cancelado por el usuario.")
            else:
                self.finished.emit(False, str(e))
        finally:
            import shutil
            try:
                if 'temp_dir' in locals() and os.path.exists(temp_dir):
                    shutil.rmtree(temp_dir)
            except:
                pass

    def stop(self):
        self._is_running = False
        if self.process:
            self.process.terminate()

class MediaProcessor:
    @staticmethod
    def get_media_duration(filepath):
        """Returns duration in seconds for video/audio, or None for images/errors"""
        ext = os.path.splitext(filepath)[1].lower()
        if ext in ['.png', '.jpg', '.jpeg', '.bmp']:
            return None
        try:
            if getattr(sys, 'frozen', False):
                ext_exe = ".exe" if os.name == 'nt' else ""
                ffmpeg_exe = os.path.join(sys._MEIPASS, f"ffmpeg{ext_exe}")
            else:
                ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
            
            cmd = [ffmpeg_exe, "-i", filepath]
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True,
                creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
            )
            _, stderr = process.communicate(timeout=5)
            
            import re
            duration_regex = re.compile(r"Duration: (\d{2}):(\d{2}):(\d{2})\.(\d+)")
            match = duration_regex.search(stderr)
            if match:
                h, m, s, _ = match.groups()
                return int(h) * 3600 + int(m) * 60 + float(s)
        except Exception:
            pass
        return None

    @staticmethod
    def validate_file(filepath, allowed_exts=None):
        if not filepath:
            return False
        # Prevenir path traversal y asegurar que es un archivo absoluto y existente
        abs_path = os.path.abspath(filepath)
        if not os.path.exists(abs_path) or not os.path.isfile(abs_path):
            raise ValueError(f"Archivo invÃ¡lido o inexistente: {filepath}")
        
        ext = os.path.splitext(abs_path)[1].lower()
        if allowed_exts:
            if ext not in allowed_exts:
                raise ValueError(f"ExtensiÃ³n no permitida: {ext}. Permitidas: {allowed_exts}")
                
        # MitigaciÃ³n DoS/Recursos: LÃ­mites de tamaÃ±o razonables (100MB imÃ¡genes, 30GB vÃ­deo/audio)
        file_size = os.path.getsize(abs_path)
        is_image = ext in ['.png', '.jpg', '.jpeg', '.bmp']
        if is_image and file_size > 100 * 1024 * 1024:
            raise ValueError(f"Archivo de imagen excede el lÃ­mite de seguridad (100MB): {file_size / (1024*1024):.1f}MB")
        elif not is_image and file_size > 30 * 1024 * 1024 * 1024:
            raise ValueError(f"Archivo de video/audio excede el lÃ­mite de seguridad (30GB): {file_size / (1024*1024*1024):.1f}GB")
            
        return abs_path

    @staticmethod
    def get_convert_command(input_file, output_file):
        """Returns safe command list to convert video to .ts for MD HD EASY modulator"""
        # Validate input file to prevent vulnerabilities
        valid_in = MediaProcessor.validate_file(input_file, ['.mp4', '.avi', '.mkv', '.mov', '.ts', '.wmv', '.flv'])
        
        if getattr(sys, 'frozen', False):
            ext = ".exe" if os.name == 'nt' else ""
            ffmpeg_exe = os.path.join(sys._MEIPASS, f"ffmpeg{ext}")
        else:
            ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
        return [
            ffmpeg_exe, "-y", "-i", valid_in,
            # Forzar resoluciÃ³n a 1080p, 30fps estables y pixel format estÃ¡ndar para compatibilidad DVB
            "-vf", "fps=30,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2",
            "-aspect", "16:9",
            "-pix_fmt", "yuv420p",
            # Mapeo estricto: Video siempre como pista 0, Primera pista de audio como 1
            "-map", "0:v:0", "-map", "0:a:0?",
            "-c:v", "libx264", 
            "-profile:v", "main", "-level", "4.0", # Perfil Main es universalmente compatible en teles
            "-g", "30", "-keyint_min", "30", # GOP estricto de 1 segundo
            "-bsf:v", "h264_mp4toannexb", 
            # CBR estricto de VÃ­deo (Constante) necesario para moduladores de hardware
            "-b:v", "8000k", "-minrate", "8000k", "-maxrate", "8000k", "-bufsize", "8000k", "-nal-hrd", "cbr",
            "-c:a", "mp2", "-b:a", "256k", "-ar", "48000", "-ac", "2", # Forzar Stereo para concatenaciÃ³n
            "-f", "mpegts",
            "-muxrate", "10M", # Relleno de TS a velocidad constante (crÃ­tico para teles que pierden la imagen)
            "-mpegts_flags", "resend_headers",
            output_file
        ]

    @staticmethod
    def get_convert_command_with_silent_audio(input_file, output_file):
        """Convierte un vÃ­deo sin audio inyectando una pista de silencio para no romper la concatenaciÃ³n"""
        valid_in = MediaProcessor.validate_file(input_file, ['.mp4', '.avi', '.mkv', '.mov', '.ts', '.wmv', '.flv'])
        if getattr(sys, 'frozen', False):
            ext = ".exe" if os.name == 'nt' else ""
            ffmpeg_exe = os.path.join(sys._MEIPASS, f"ffmpeg{ext}")
        else:
            ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
        return [
            ffmpeg_exe, "-y", "-i", valid_in,
            "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
            "-vf", "fps=30,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2",
            "-aspect", "16:9",
            "-pix_fmt", "yuv420p",
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", 
            "-profile:v", "main", "-level", "4.0",
            "-g", "30", "-keyint_min", "30", 
            "-bsf:v", "h264_mp4toannexb", 
            "-b:v", "8000k", "-minrate", "8000k", "-maxrate", "8000k", "-bufsize", "8000k", "-nal-hrd", "cbr",
            "-c:a", "mp2", "-b:a", "256k", "-ar", "48000", "-ac", "2",
            "-shortest", # Importante para que el silencio termine con el vÃ­deo
            "-f", "mpegts",
            "-muxrate", "10M", 
            "-mpegts_flags", "resend_headers",
            output_file
        ]

    @staticmethod
    def prepare_images_for_carousel(image_files, temp_dir):
        """Standardizes all images to 1920x1080 to prevent FFmpeg concat demuxer errors"""
        from PyQt5.QtGui import QImage, QPainter, QColor, QImageReader
        from PyQt5.QtCore import Qt
        import os
        
        standardized_files = []
        for i, img_path in enumerate(image_files):
            valid_img = MediaProcessor.validate_file(img_path, ['.png', '.jpg', '.jpeg', '.bmp'])
            if not valid_img:
                continue
                
            # Evitar bombas de descompresiÃ³n leyendo solo el tamaÃ±o antes de cargar la imagen entera en RAM
            reader = QImageReader(valid_img)
            size = reader.size()
            if size.width() > 16384 or size.height() > 16384:
                raise ValueError(f"Dimensiones de imagen demasiado grandes para procesar: {size.width()}x{size.height()}")
                
            img = reader.read()
            if img.isNull():
                continue
                
            # Create a 1920x1080 black canvas
            canvas = QImage(1920, 1080, QImage.Format_RGB32)
            canvas.fill(QColor(0, 0, 0))
            
            # Scale image keeping aspect ratio
            scaled_img = img.scaled(1920, 1080, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            
            # Draw centered
            painter = QPainter(canvas)
            x = (1920 - scaled_img.width()) // 2
            y = (1080 - scaled_img.height()) // 2
            painter.drawImage(x, y, scaled_img)
            painter.end()
            
            out_path = os.path.join(temp_dir, f"frame_{i:04d}.jpg")
            canvas.save(out_path, "JPEG", 90)
            standardized_files.append(out_path)
            
        return standardized_files

    @staticmethod
    def generate_carousel_concat_file(image_files, duration_per_image=5, temp_dir=None):
        """Generates a text file for FFmpeg concat demuxer"""
        if temp_dir:
            path = os.path.join(temp_dir, "concat_carousel.txt")
            with open(path, 'w', encoding='utf-8') as f:
                for img in image_files:
                    safe_path = img.replace('\\', '/')
                    f.write(f"file '{safe_path}'\n")
                    f.write(f"duration {duration_per_image}\n")
                if image_files:
                    safe_path = image_files[-1].replace('\\', '/')
                    f.write(f"file '{safe_path}'\n")
            return path
        else:
            fd, path = tempfile.mkstemp(suffix=".txt", text=True)
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                for img in image_files:
                    # FFmpeg requires forward slashes or escaped backslashes in the concat file
                    safe_path = img.replace('\\', '/')
                    f.write(f"file '{safe_path}'\n")
                    f.write(f"duration {duration_per_image}\n")
                # The last image needs to be repeated in the file without a duration to ensure it displays correctly at the end
                if image_files:
                    safe_path = image_files[-1].replace('\\', '/')
                    f.write(f"file '{safe_path}'\n")
            return path

    @staticmethod
    def get_carousel_command(concat_file, audio_file, output_file):
        """Returns safe command list to create carousel from images and audio for MD HD EASY modulator"""
        # We use -safe 0 to allow absolute paths in the concat file
        if getattr(sys, 'frozen', False):
            ext = ".exe" if os.name == 'nt' else ""
            ffmpeg_exe = os.path.join(sys._MEIPASS, f"ffmpeg{ext}")
        else:
            ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
        
        command = [
            ffmpeg_exe, "-y", 
            "-f", "concat", "-safe", "0", "-i", concat_file
        ]
        
        if audio_file:
            valid_audio = MediaProcessor.validate_file(audio_file, ['.mp3', '.wav', '.aac', '.ogg', '.m4a'])
            # -stream_loop -1 makes the audio loop indefinitely
            command.extend(["-stream_loop", "-1", "-i", valid_audio])
            
        # Mapeo estricto de pistas para la TV (VÃ­deo en pista 0)
        command.extend(["-map", "0:v:0"])
        if audio_file:
            command.extend(["-map", "1:a:0"])
            
        command.extend([
            # Images are already 1920x1080, just enforce 30fps and format
            "-vf", "fps=30,format=yuv420p",
            "-c:v", "libx264", 
            "-profile:v", "main", "-level", "4.0",
            "-g", "30", "-keyint_min", "30", 
            "-bsf:v", "h264_mp4toannexb", 
            "-b:v", "8000k", "-minrate", "8000k", "-maxrate", "8000k", "-bufsize", "8000k", "-nal-hrd", "cbr"
        ])
        
        if audio_file:
            command.extend([
                "-c:a", "mp2", "-b:a", "256k", "-ar", "48000", "-ac", "2",
                "-shortest"
            ])
            
        command.extend([
            "-f", "mpegts",
            "-muxrate", "10M",
            "-mpegts_flags", "resend_headers", # Fuerza reenvÃ­o de PMT/PAT
            output_file
        ])
        
        return command

