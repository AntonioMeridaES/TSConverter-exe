import os
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QFileDialog, QTextEdit,
                             QListWidget, QAbstractItemView, QSpinBox)
from PyQt5.QtCore import Qt
from core.ffmpeg_processor import FFmpegWorker, MediaProcessor
from ui.progress_ring import ProgressRing
from ui.drag_drop_list import DragDropListWidget

class CarouselView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.worker = None
        self.concat_file = None
        self.temp_dir = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        
        # Images selection
        img_layout = QHBoxLayout()
        self.img_list = DragDropListWidget(allowed_extensions=['.png', '.jpg', '.jpeg', '.mp3', '.wav', '.aac', '.ogg'])
        self.img_list.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.img_list.filesDropped.connect(self.handle_files_dropped)
        btn_add_img = QPushButton("Añadir\nImágenes")
        btn_add_img.clicked.connect(self.add_images)
        btn_rm_img = QPushButton("Quitar\nSelección")
        btn_rm_img.clicked.connect(self.remove_images)
        
        img_btn_layout = QVBoxLayout()
        img_btn_layout.addWidget(btn_add_img)
        img_btn_layout.addWidget(btn_rm_img)
        img_btn_layout.addStretch()
        
        img_layout.addWidget(self.img_list)
        img_layout.addLayout(img_btn_layout)
        
        # Duration per image
        dur_layout = QHBoxLayout()
        dur_layout.addWidget(QLabel("Duración por imagen (seg):"))
        
        self.dur_value = 5
        self.btn_dur_minus = QPushButton("−")
        self.btn_dur_minus.setFixedSize(36, 36)
        self.btn_dur_minus.setStyleSheet("padding: 0px; border-radius: 6px; font-size: 20px; font-family: 'Arial', sans-serif; line-height: 36px;")
        self.btn_dur_minus.clicked.connect(self.decrease_duration)
        
        self.lbl_dur_value = QLabel(str(self.dur_value))
        self.lbl_dur_value.setAlignment(Qt.AlignCenter)
        self.lbl_dur_value.setFixedSize(36, 36)
        self.lbl_dur_value.setStyleSheet("background-color: #F8F6FA; border: 2px solid #c4bed8; border-radius: 4px; font-weight: bold; font-size: 16px;")
        
        self.btn_dur_plus = QPushButton("+")
        self.btn_dur_plus.setFixedSize(36, 36)
        self.btn_dur_plus.setStyleSheet("padding: 0px; border-radius: 6px; font-size: 20px; font-family: 'Arial', sans-serif; line-height: 36px;")
        self.btn_dur_plus.clicked.connect(self.increase_duration)
        
        dur_layout.addWidget(self.btn_dur_minus)
        dur_layout.addWidget(self.lbl_dur_value)
        dur_layout.addWidget(self.btn_dur_plus)
        dur_layout.addStretch()

        # Audio selection
        audio_layout = QHBoxLayout()
        self.audio_edit = QLineEdit()
        self.audio_edit.setReadOnly(True)
        btn_browse_audio = QPushButton("Buscar")
        btn_browse_audio.clicked.connect(self.browse_audio)
        audio_layout.addWidget(QLabel("Audio:"))
        audio_layout.addWidget(self.audio_edit)
        audio_layout.addWidget(btn_browse_audio)
        
        # Output selection
        output_layout = QHBoxLayout()
        self.output_edit = QLineEdit()
        self.output_edit.setReadOnly(True)
        btn_browse_out = QPushButton("Buscar")
        btn_browse_out.clicked.connect(self.browse_output)
        output_layout.addWidget(QLabel("Salida:"))
        output_layout.addWidget(self.output_edit)
        output_layout.addWidget(btn_browse_out)
        
        # Log and progress
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        
        # Modern Circular Progress Ring
        self.progress_ring = ProgressRing()
        self.progress_ring.hide()
        
        # Center the ring horizontally
        ring_layout = QHBoxLayout()
        ring_layout.addStretch()
        ring_layout.addWidget(self.progress_ring)
        ring_layout.addStretch()
        
        # Action
        self.btn_create = QPushButton("Crear Carrusel .TS")
        self.btn_create.clicked.connect(self.start_creation)
        
        self.btn_cancel = QPushButton("Cancelar")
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
        label_hint.setStyleSheet("color: #9e93c1; font-size: 13px; font-weight: normal; margin-bottom: 5px;")
        
        layout.addWidget(label_title)
        layout.addWidget(label_hint)
        layout.addLayout(img_layout)
        layout.addLayout(dur_layout)
        layout.addLayout(audio_layout)
        layout.addLayout(output_layout)
        layout.addWidget(QLabel("Registro:"))
        layout.addWidget(self.log_text)
        layout.addLayout(ring_layout)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)

    def reset_ui(self):
        """Limpia el registro y oculta el anillo de progreso al entrar en la vista"""
        self.log_text.clear()
        self.progress_ring.hide()
        self.progress_ring.setValue(0)
        self.img_list.clear()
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
            self.img_list.addItems(images)
        if audio_file:
            self.audio_edit.setText(audio_file)

    def add_images(self):
        files, _ = QFileDialog.getOpenFileNames(self, "Seleccionar Imágenes", "", "Imágenes (*.png *.jpg *.jpeg)")
        if files:
            self.img_list.addItems(files)

    def remove_images(self):
        for item in self.img_list.selectedItems():
            self.img_list.takeItem(self.img_list.row(item))

    def browse_audio(self):
        file, _ = QFileDialog.getOpenFileName(self, "Seleccionar Audio", "", "Audio (*.mp3 *.wav *.aac *.ogg)")
        if file:
            self.audio_edit.setText(file)

    def browse_output(self):
        file, _ = QFileDialog.getSaveFileName(self, "Guardar Carrusel .TS", "Video01.ts", "Transport Stream (*.ts)")
        if file:
            self.output_edit.setText(file)

    def start_creation(self):
        images = [self.img_list.item(i).text() for i in range(self.img_list.count())]
        audio_file = self.audio_edit.text()
        output_file = self.output_edit.text()
        duration = self.dur_value
        
        self.log_text.clear() # Limpiar el log antes de empezar
        
        if not images or not output_file:
            self.log_text.append("Error: Faltan imágenes o archivo de salida.")
            return

        # Optional audio handling
        if not audio_file:
            self.log_text.append("Aviso: No se seleccionó audio. El carrusel se creará sin sonido.")

        self.btn_create.setEnabled(False)
        self.btn_cancel.setEnabled(True)
        self.progress_ring.setValue(0)
        self.progress_ring.show()
        
        # Generate concat file
        try:
            import tempfile
            self.temp_dir = tempfile.mkdtemp()
            self.log_text.append("Estandarizando imágenes a 1920x1080...")
            standardized_images = MediaProcessor.prepare_images_for_carousel(images, self.temp_dir)
            
            if not standardized_images:
                raise ValueError("No se pudo procesar ninguna imagen.")
                
            self.concat_file = MediaProcessor.generate_carousel_concat_file(standardized_images, duration, self.temp_dir)
        except Exception as e:
            self.log_text.append(f"Error creando lista de imágenes: {e}")
            self.btn_create.setEnabled(True)
            self.btn_cancel.setEnabled(False)
            self.progress_ring.hide()
            return

        try:
            command = MediaProcessor.get_carousel_command(self.concat_file, audio_file, output_file)
            self.log_text.append(f"Iniciando: {' '.join(command)}")
            
            # Calculamos la duración exacta del carrusel para el anillo de progreso
            total_duration_secs = len(images) * duration
            self.worker = FFmpegWorker(command, total_duration=total_duration_secs)
            self.worker.progress.connect(self.update_log)
            self.worker.percentage.connect(self.progress_ring.setValue)
            self.worker.finished.connect(self.creation_finished)
            self.worker.start()
        except ValueError as ve:
            self.log_text.append(f"Error de validación: {str(ve)}")
            self.creation_finished(False, "Proceso abortado por seguridad.")
        except Exception as e:
            self.log_text.append(f"Error inesperado: {str(e)}")
            self.creation_finished(False, "Error en la creación del comando.")

    def cancel_creation(self):
        if self.worker and self.worker.isRunning():
            self.btn_cancel.setEnabled(False)
            self.log_text.append("\nAbortando proceso a petición del usuario...")
            self.worker.stop()

    def update_log(self, text):
        self.log_text.append(text)
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def creation_finished(self, success, message):
        self.progress_ring.hide()
        self.btn_create.setEnabled(True)
        self.btn_cancel.setEnabled(False)
        self.log_text.append(f"\n--- {'ÉXITO' if success else 'ERROR'} ---")
        self.log_text.append(message)
        
        # Cleanup temp files
        if self.concat_file and os.path.exists(self.concat_file):
            try:
                os.remove(self.concat_file)
            except:
                pass
                
        if self.temp_dir and os.path.exists(self.temp_dir):
            import shutil
            try:
                shutil.rmtree(self.temp_dir)
            except:
                pass
