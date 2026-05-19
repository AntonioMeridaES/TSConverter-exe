from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QFileDialog, QTextEdit, 
                             QListWidget, QSpinBox)
from PyQt5.QtCore import Qt
from core.ffmpeg_processor import SequenceWorker, MediaProcessor
from ui.progress_ring import ProgressRing
from ui.drag_drop_list import DragDropListWidget

class ConverterView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.worker = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        
        # Input selection with list
        self.file_list = DragDropListWidget(allowed_extensions=['.mp4', '.avi', '.mkv', '.mov', '.ts', '.jpg', '.jpeg', '.png', '.bmp'])
        self.file_list.filesDropped.connect(self.add_files_list)
        btn_add = QPushButton("Añadir")
        btn_add.clicked.connect(self.add_files)
        btn_up = QPushButton("Subir")
        btn_up.clicked.connect(self.move_up)
        btn_down = QPushButton("Bajar")
        btn_down.clicked.connect(self.move_down)
        btn_remove = QPushButton("Eliminar")
        btn_remove.clicked.connect(self.remove_file)
        
        list_controls = QHBoxLayout()
        list_controls.addWidget(btn_add)
        list_controls.addWidget(btn_up)
        list_controls.addWidget(btn_down)
        list_controls.addWidget(btn_remove)
        
        # Duration for images
        dur_layout = QHBoxLayout()
        dur_layout.addWidget(QLabel("Duración imágenes (seg):"))
        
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
        
        # Output selection
        output_layout = QHBoxLayout()
        self.output_edit = QLineEdit()
        self.output_edit.setPlaceholderText("Ruta de salida (.ts)...")
        self.output_edit.setReadOnly(True)
        btn_browse_out = QPushButton("Buscar")
        btn_browse_out.clicked.connect(self.browse_output)
        output_layout.addWidget(QLabel("Salida: "))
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
        
        # Action buttons
        self.btn_convert = QPushButton("Convertir a .TS")
        self.btn_convert.clicked.connect(self.start_conversion)
        
        self.btn_cancel = QPushButton("Cancelar")
        self.btn_cancel.setEnabled(False)
        self.btn_cancel.clicked.connect(self.cancel_conversion)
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
        btn_layout.addWidget(self.btn_convert)
        btn_layout.addWidget(self.btn_cancel)
        
        layout.addWidget(QLabel("Archivos:"))
        layout.addWidget(self.file_list)
        layout.addLayout(list_controls)
        layout.addLayout(dur_layout)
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
        self.file_list.clear()
        self.output_edit.clear()
        self.dur_value = 5
        self.lbl_dur_value.setText(str(self.dur_value))
        self.btn_convert.setEnabled(True)
        self.btn_cancel.setEnabled(False)

    def decrease_duration(self):
        if self.dur_value > 1:
            self.dur_value -= 1
            self.lbl_dur_value.setText(str(self.dur_value))

    def increase_duration(self):
        if self.dur_value < 3600:
            self.dur_value += 1
            self.lbl_dur_value.setText(str(self.dur_value))

    def add_files_list(self, files):
        if files:
            for f in files:
                self.file_list.addItem(f)
            
            # Auto-set output based on the first file if not set
            if self.file_list.count() > 0 and not self.output_edit.text():
                import os
                first_file = self.file_list.item(0).text()
                dir_name = os.path.dirname(first_file)
                out_file = os.path.join(dir_name, "Video01.ts").replace('\\', '/')
                self.output_edit.setText(out_file)

    def add_files(self):
        files, _ = QFileDialog.getOpenFileNames(self, "Seleccionar Archivos (Vídeos e Imágenes)", "", "Medios (*.mp4 *.avi *.mkv *.mov *.ts *.jpg *.jpeg *.png *.bmp)")
        if files:
            self.add_files_list(files)

    def move_up(self):
        row = self.file_list.currentRow()
        if row > 0:
            item = self.file_list.takeItem(row)
            self.file_list.insertItem(row - 1, item)
            self.file_list.setCurrentRow(row - 1)
            
    def move_down(self):
        row = self.file_list.currentRow()
        if row < self.file_list.count() - 1 and row != -1:
            item = self.file_list.takeItem(row)
            self.file_list.insertItem(row + 1, item)
            self.file_list.setCurrentRow(row + 1)
            
    def remove_file(self):
        row = self.file_list.currentRow()
        if row != -1:
            self.file_list.takeItem(row)

    def browse_output(self):
        file, _ = QFileDialog.getSaveFileName(self, "Guardar Video .TS", "Video01.ts", "Transport Stream (*.ts)")
        if file:
            self.output_edit.setText(file)

    def start_conversion(self):
        items = [self.file_list.item(i).text() for i in range(self.file_list.count())]
        output_file = self.output_edit.text()
        image_duration = self.dur_value
        
        self.log_text.clear() # Limpiar el log antes de empezar

        if not items or not output_file:
            self.log_text.append("Error: Faltan archivos por seleccionar o ruta de salida.")
            return

        try:
            self.log_text.append("Iniciando procesamiento de secuencia mixta...")
            self.worker = SequenceWorker(items, output_file, image_duration)
            self.worker.progress.connect(self.progress_ring.setValue)
            self.worker.log.connect(self.update_log)
            self.worker.finished.connect(self.conversion_finished)
            
            self.btn_convert.setEnabled(False)
            self.btn_cancel.setEnabled(True)
            self.progress_ring.setValue(0)
            self.progress_ring.show()
            self.worker.start()
        except ValueError as ve:
            self.log_text.append(f"Error de validación: {str(ve)}")
        except Exception as e:
            self.log_text.append(f"Error inesperado: {str(e)}")

    def cancel_conversion(self):
        if self.worker and self.worker.isRunning():
            self.btn_cancel.setEnabled(False)
            self.log_text.append("\nAbortando proceso a petición del usuario...")
            self.worker.stop()

    def update_log(self, text):
        self.log_text.append(text)
        # Auto-scroll to bottom
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def conversion_finished(self, success, message):
        self.progress_ring.hide()
        self.btn_convert.setEnabled(True)
        self.btn_cancel.setEnabled(False)
        self.log_text.append(f"\n--- {'ÉXITO' if success else 'ERROR'} ---")
        self.log_text.append(message)
