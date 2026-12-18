import os
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QFileDialog, QTextEdit,
                             QListWidget, QAbstractItemView, QSpinBox, QListWidgetItem, QMessageBox)
from PyQt5.QtCore import Qt, QSize
from gui_views.icon_helper import qta
from app_core.ffmpeg_processor import FFmpegWorker, MediaProcessor
from gui_views.progress_ring import ProgressRing
from gui_views.drag_drop_list import DragDropListWidget


class CarouselView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.worker = None
        self.concat_file = None
        self.temp_dir = None
        self.audio_path = ""
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Images selection
        img_layout = QHBoxLayout()
        self.img_list = DragDropListWidget(allowed_extensions=['.png', '.jpg', '.jpeg', '.mp3', '.wav', '.aac', '.ogg'])
        self.img_list.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.img_list.filesDropped.connect(self.handle_files_dropped)
        
        btn_add_img = QPushButton(" Añadir\nImágenes")
        btn_add_img.setIcon(qta.icon('mdi.plus', color='#0E7490'))
        btn_add_img.clicked.connect(self.add_images)
        btn_add_img.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                color: #0E7490;
                border: 2px solid #CBD5E1;
                padding: 8px 12px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        
        btn_rm_img = QPushButton(" Quitar\nSelección")
        btn_rm_img.setIcon(qta.icon('mdi.delete', color='#0E7490'))
        btn_rm_img.clicked.connect(self.remove_images)
        btn_rm_img.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                color: #0E7490;
                border: 2px solid #CBD5E1;
                padding: 8px 12px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        
        img_btn_layout = QVBoxLayout()
        img_btn_layout.setSpacing(8)
        img_btn_layout.addWidget(btn_add_img)
        img_btn_layout.addWidget(btn_rm_img)
        img_btn_layout.addStretch()
        
        img_layout.addWidget(self.img_list)
        img_layout.addLayout(img_btn_layout)
        
        # Duration per image with stepper style
        dur_layout = QHBoxLayout()
        dur_label = QLabel(" Duración por imagen (seg):")
        dur_layout.addWidget(dur_label)
        
        self.dur_value = 5
        self.btn_dur_minus = QPushButton()
        self.btn_dur_minus.setIcon(qta.icon('mdi.minus', color='#0E7490'))
        self.btn_dur_minus.setFixedSize(36, 36)
        self.btn_dur_minus.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                border: 2px solid #CBD5E1;
                border-radius: 18px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        self.btn_dur_minus.clicked.connect(self.decrease_duration)
        
        self.lbl_dur_value = QLabel(str(self.dur_value))
        self.lbl_dur_value.setAlignment(Qt.AlignCenter)
        self.lbl_dur_value.setFixedSize(36, 36)
        self.lbl_dur_value.setStyleSheet("background-color: #ECFEFF; border: 2px solid #CBD5E1; border-radius: 4px; font-weight: bold; font-size: 16px;")
        
        self.btn_dur_plus = QPushButton()
        self.btn_dur_plus.setIcon(qta.icon('mdi.plus', color='#0E7490'))
        self.btn_dur_plus.setFixedSize(36, 36)
        self.btn_dur_plus.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                border: 2px solid #CBD5E1;
                border-radius: 18px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        self.btn_dur_plus.clicked.connect(self.increase_duration)
        
        dur_layout.addWidget(self.btn_dur_minus)
        dur_layout.addWidget(self.lbl_dur_value)
        dur_layout.addWidget(self.btn_dur_plus)
        dur_layout.addStretch()
 
        # Audio selection
        audio_layout = QHBoxLayout()
        self.audio_edit = QLineEdit()
        self.audio_edit.setReadOnly(True)
        self.audio_edit.setPlaceholderText("Arrastra un audio o búscalo...")
        btn_browse_audio = QPushButton(" Buscar")
        btn_browse_audio.setIcon(qta.icon('mdi.folder-search', color='#0E7490'))
        btn_browse_audio.clicked.connect(self.browse_audio)
        btn_browse_audio.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                color: #0E7490;
                border: 2px solid #CBD5E1;
                padding: 8px 16px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        audio_layout.addWidget(QLabel("Audio:"))
        audio_layout.addWidget(self.audio_edit)
        audio_layout.addWidget(btn_browse_audio)
        
        # Output selection
        output_layout = QHBoxLayout()
        self.output_edit = QLineEdit()
        self.output_edit.setReadOnly(True)
        self.output_edit.setPlaceholderText("Ruta de salida (.ts)...")
        btn_browse_out = QPushButton(" Buscar")
        btn_browse_out.setIcon(qta.icon('mdi.folder-search', color='#0E7490'))
        btn_browse_out.clicked.connect(self.browse_output)
        btn_browse_out.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                color: #0E7490;
                border: 2px solid #CBD5E1;
                padding: 8px 16px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        output_layout.addWidget(QLabel("Salida:"))
        output_layout.addWidget(self.output_edit)
        output_layout.addWidget(btn_browse_out)
        
        # Log and progress with Console design
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setStyleSheet("""
            QTextEdit {
                background-color: #ECFEFF;
                color: #333333;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 13px;
                border: 2px solid #CBD5E1;
                border-radius: 8px;
                padding: 10px;
            }
        """)
        
        # Modern Circular Progress Ring
        self.progress_ring = ProgressRing()
        self.progress_ring.hide()
        
        # Center the ring horizontally
        ring_layout = QHBoxLayout()
        ring_layout.addStretch()
        ring_layout.addWidget(self.progress_ring)
        ring_layout.addStretch()

        # Post-completion action buttons (Open Folder & Play)
        self.btn_open_result = QPushButton(" Abrir Ruta del Archivo")
        self.btn_open_result.setIcon(qta.icon('mdi.folder-open', color='#FFFFFF'))
        self.btn_open_result.clicked.connect(self.open_result)
        self.btn_open_result.hide()
        self.btn_open_result.setStyleSheet("""
            QPushButton {
                background-color: #0E7490;
                color: white;
                border: none;
                padding: 10px 16px;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #574b9b;
            }
        """)

        self.btn_play_result = QPushButton(" Reproducir")
        self.btn_play_result.setIcon(qta.icon('mdi.play', color='#FFFFFF'))
        self.btn_play_result.clicked.connect(self.play_result)
        self.btn_play_result.hide()
        self.btn_play_result.setStyleSheet("""
            QPushButton {
                background-color: #0E7490;
                color: white;
                border: none;
                padding: 10px 16px;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #574b9b;
            }
        """)

        self.action_layout = QHBoxLayout()
        self.action_layout.addWidget(self.btn_open_result)
        self.action_layout.addWidget(self.btn_play_result)
        
        # Action
        self.btn_create = QPushButton(" Crear Carrusel .TS")
        self.btn_create.setIcon(qta.icon('mdi.view-carousel', color='#FFFFFF'))
        self.btn_create.clicked.connect(self.start_creation)
        
        self.btn_cancel = QPushButton(" Cancelar")
        self.btn_cancel.setIcon(qta.icon('mdi.close', color='#FFFFFF'))
        self.btn_cancel.setEnabled(False)
        self.btn_cancel.clicked.connect(self.cancel_creation)
        self.btn_cancel.setStyleSheet("""
            QPushButton {
                background-color: #d9534f;
            }
            QPushButton:hover {
                background-color: #c9302c;
            }
            QPushButton:pressed {
                background-color: #ac2925;
            }
            QPushButton:disabled {
                background-color: #f2dede;
                color: #b94a48;
            }
        """)
        
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.btn_create)
        btn_layout.addWidget(self.btn_cancel)
        
        # Titles and hints
        label_title = QLabel("Imágenes (Orden de aparición):")
        label_hint = QLabel("<i>Formato recomendado: 1920x1080 (16:9) para evitar bordes negros.</i>")
        label_hint.setStyleSheet("color: #06B6D4; font-size: 13px; font-weight: normal; margin-bottom: 5px;")
        
        layout.addWidget(label_title)
        layout.addWidget(label_hint)
        layout.addLayout(img_layout)
        layout.addLayout(dur_layout)
        layout.addLayout(audio_layout)
        layout.addLayout(output_layout)
        layout.addWidget(QLabel("Registro:"))
        layout.addWidget(self.log_text)
        layout.addLayout(ring_layout)
        layout.addLayout(self.action_layout)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)

    def reset_ui(self):
        """Limpia el registro y oculta el anillo de progreso al entrar en la vista"""
        self.log_text.clear()
        self.progress_ring.hide()
        self.progress_ring.setValue(0)
        self.btn_open_result.hide()
        self.btn_play_result.hide()
        self.img_list.clear()
        self.audio_path = ""
        self.audio_edit.clear()
        self.output_edit.clear()
        self.dur_value = 5
        self.lbl_dur_value.setText(str(self.dur_value))
        self.btn_create.setEnabled(True)
        self.btn_cancel.setEnabled(False)

    def decrease_duration(self):
        if self.dur_value > 1:
            self.dur_value -= 1
            self.lbl_dur_value.setText(str(self.dur_value))

    def increase_duration(self):
        if self.dur_value < 3600:
            self.dur_value += 1
            self.lbl_dur_value.setText(str(self.dur_value))

    def add_image_items(self, files):
        if files:
            for f in files:
                item = QListWidgetItem()
                item.setText(f"{os.path.basename(f)}")
                item.setIcon(qta.icon("mdi.image", color="#0E7490"))
                item.setData(Qt.UserRole, f)
                self.img_list.addItem(item)

    def handle_files_dropped(self, files):
        images = []
        audio_file = None
        for f in files:
            ext = os.path.splitext(f)[1].lower()
            if ext in ['.png', '.jpg', '.jpeg']:
                images.append(f)
            elif ext in ['.mp3', '.wav', '.aac', '.ogg']:
                audio_file = f
        
        if images:
            self.add_image_items(images)
        if audio_file:
            self.set_audio_path(audio_file)

    def add_images(self):
        files, _ = QFileDialog.getOpenFileNames(self, "Seleccionar Imágenes", "", "Imágenes (*.png *.jpg *.jpeg)")
        if files:
            self.add_image_items(files)

    def remove_images(self):
        for item in self.img_list.selectedItems():
            self.img_list.takeItem(self.img_list.row(item))

    def set_audio_path(self, path):
        if not path:
            self.audio_path = ""
            self.audio_edit.setText("")
            return

        self.audio_path = path
        duration_str = ""

        try:
            duration = MediaProcessor.get_media_duration(path)
            if duration is not None:
                h = int(duration // 3600)
                m = int((duration % 3600) // 60)
                s = int(duration % 60)

                if h > 0:
                    duration_str = f" ({h:02d}:{m:02d}:{s:02d})"
                else:
                    duration_str = f" ({m:02d}:{s:02d})"
        except Exception:
            pass

        self.audio_edit.setText(f"{os.path.basename(path)}{duration_str}")

    def browse_audio(self):
        file, _ = QFileDialog.getOpenFileName(self, "Seleccionar Audio", "", "Audio (*.mp3 *.wav *.aac *.ogg)")
        if file:
            self.set_audio_path(file)

    def browse_output(self):
        file, _ = QFileDialog.getSaveFileName(self, "Guardar Carrusel .TS", "Video01.ts", "Transport Stream (*.ts)")
        if file:
            self.output_edit.setText(file)

    def start_creation(self):
        images = [self.img_list.item(i).data(Qt.UserRole) for i in range(self.img_list.count())]
        audio_file = self.audio_path
        output_file = self.output_edit.text()
        duration = self.dur_value
        
        self.log_text.clear()  # Limpiar el log antes de empezar
        self.btn_open_result.hide()
        self.btn_play_result.hide()
        
        if not images or not output_file:
            self.update_log("Error: Faltan imágenes o archivo de salida.")
            return

        if os.path.exists(output_file):
            import sys
            overwrite = False

            if sys.platform == 'win32':
                import ctypes
                # MB_YESNO = 4, MB_ICONWARNING = 48, MB_DEFBUTTON2 = 256, IDYES = 6
                ret = ctypes.windll.user32.MessageBoxW(
                    0,
                    f"El archivo '{os.path.basename(output_file)}' ya existe.\n¿Desea reemplazarlo?",
                    "Confirmar guardar como",
                    4 | 48 | 256
                )
                if ret == 6:
                    overwrite = True
            else:
                reply = QMessageBox.question(
                    self, 
                    "Confirmar guardar como",
                    f"El archivo '{os.path.basename(output_file)}' ya existe.\n¿Desea reemplazarlo?",
                    QMessageBox.Yes | QMessageBox.No, 
                    QMessageBox.No
                )
                if reply == QMessageBox.Yes:
                    overwrite = True
            
            if not overwrite:
                self.update_log("Creación cancelada: el archivo de salida ya existe y se decidió no sobrescribir.")
                return

        # Optional audio handling
        if not audio_file:
            self.update_log("Aviso: No se seleccionó audio. El carrusel se creará sin sonido.")

        self.btn_create.setEnabled(False)
        self.btn_cancel.setEnabled(True)
        self.progress_ring.setValue(0)
        self.progress_ring.show()
        
        # Generate concat file
        try:
            import tempfile
            self.temp_dir = tempfile.mkdtemp()
            self.update_log("Estandarizando imágenes a 1920x1080...")
            standardized_images = MediaProcessor.prepare_images_for_carousel(images, self.temp_dir)
            
            if not standardized_images:
                raise ValueError("No se pudo procesar ninguna imagen.")
                
            self.concat_file = MediaProcessor.generate_carousel_concat_file(standardized_images, duration, self.temp_dir)
        except Exception as e:
            self.update_log(f"Error creando lista de imágenes: {e}")
            self.btn_create.setEnabled(True)
            self.btn_cancel.setEnabled(False)
            self.progress_ring.hide()
            return

        try:
            command = MediaProcessor.get_carousel_command(self.concat_file, audio_file, output_file)
            self.update_log(f"Iniciando: {' '.join(command)}")
            
            # Calculamos la duración exacta del carrusel para el anillo de progreso
            total_duration_secs = len(images) * duration
            self.worker = FFmpegWorker(command, total_duration=total_duration_secs)
            self.worker.progress.connect(self.update_log)
            self.worker.percentage.connect(self.progress_ring.setValue)
            self.worker.finished.connect(self.creation_finished)
            self.worker.start()
        except ValueError as ve:
            self.update_log(f"Error de validación: {str(ve)}")
            self.creation_finished(False, "Proceso abortado por seguridad.")
        except Exception as e:
            self.update_log(f"Error inesperado: {str(e)}")
            self.creation_finished(False, "Error en la creación del comando.")

    def cancel_creation(self):
        if self.worker and self.worker.isRunning():
            self.btn_cancel.setEnabled(False)
            self.update_log("\nAbortando proceso a petición del usuario...")
            self.worker.stop()

    def update_log(self, text):
        stripped = text.strip()
        if not stripped:
            self.log_text.append("")
            return
            
        is_bold = False
        if any(keyword in stripped for keyword in ["Error", "ERROR", "falló", "inválido", "inexistente", "excede", "cancelado"]):
            color = "#c53030"  # Dark red
            is_bold = True
        elif any(keyword in stripped for keyword in ["ÉXITO", "completado exitosamente", "completada con éxito"]):
            color = "#2e7d32"  # Dark green
            is_bold = True
        elif any(keyword in stripped for keyword in ["Iniciando", "Procesando", "Uniendo", "Estandarizando", "Aviso"]):
            color = "#c27803"  # Dark golden/amber
        else:
            color = "#333333"  # Default text color

        # Compatible con Python 3.8:
        # no usamos text.replace("\n", "<br>") dentro del f-string.
        safe_text = text.replace("\n", "<br>")
            
        if is_bold:
            formatted_text = f'<b style="color: {color}; font-size: 14px;">{safe_text}</b>'
        else:
            formatted_text = f'<span style="color: {color};">{safe_text}</span>'

        self.log_text.append(formatted_text)
        
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def creation_finished(self, success, message):
        self.progress_ring.hide()
        self.btn_create.setEnabled(True)
        self.btn_cancel.setEnabled(False)
        self.update_log(f"\n--- {'ÉXITO' if success else 'ERROR'} ---")
        self.update_log(message)
        
        if success:
            self.btn_open_result.show()
            self.btn_play_result.show()
        
        # Cleanup temp files
        if self.concat_file and os.path.exists(self.concat_file):
            try:
                os.remove(self.concat_file)
            except Exception:
                pass
                
        if self.temp_dir and os.path.exists(self.temp_dir):
            import shutil
            try:
                shutil.rmtree(self.temp_dir)
            except Exception:
                pass

    def open_result(self):
        import subprocess
        import sys

        output_file = self.output_edit.text()
        if output_file and os.path.exists(output_file):
            try:
                if os.name == 'nt':
                    subprocess.Popen(f'explorer /select,"{os.path.normpath(output_file)}"')
                else:
                    dir_path = os.path.dirname(output_file)
                    os.system(f'open "{dir_path}"' if sys.platform == 'darwin' else f'xdg-open "{dir_path}"')
            except Exception as e:
                self.update_log(f"No se pudo abrir la carpeta: {str(e)}")

    def play_result(self):
        import sys

        output_file = self.output_edit.text()
        if output_file and os.path.exists(output_file):
            try:
                if os.name == 'nt':
                    os.startfile(output_file)
                else:
                    import subprocess
                    subprocess.call(['open', output_file] if sys.platform == 'darwin' else ['xdg-open', output_file])
            except Exception as e:
                self.update_log(f"No se pudo reproducir el archivo: {str(e)}")