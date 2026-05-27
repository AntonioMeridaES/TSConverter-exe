import os
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QFileDialog, QTextEdit, 
                             QListWidget, QSpinBox, QListWidgetItem, QMessageBox)
from PyQt5.QtCore import Qt, QSize
from gui_views.icon_helper import qta
from app_core.ffmpeg_processor import SequenceWorker, MediaProcessor
from gui_views.progress_ring import ProgressRing
from gui_views.drag_drop_list import DragDropListWidget


class ConverterView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.worker = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Input selection with list
        self.file_list = DragDropListWidget(allowed_extensions=['.mp4', '.avi', '.mkv', '.mov', '.ts', '.jpg', '.jpeg', '.png', '.bmp'])
        self.file_list.filesDropped.connect(self.add_files_list)
        
        # Buttons with hierarchy
        btn_add = QPushButton(" Añadir")
        btn_add.setIcon(qta.icon('mdi.plus', color='#463a86'))
        btn_add.clicked.connect(self.add_files)
        btn_add.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                color: #463a86;
                border: 2px solid #c4bed8;
                padding: 6px 14px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        
        btn_up = QPushButton(" Subir")
        btn_up.setIcon(qta.icon('mdi.chevron-up', color='#463a86'))
        btn_up.clicked.connect(self.move_up)
        btn_up.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                color: #463a86;
                border: 2px solid #c4bed8;
                padding: 6px 14px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        
        btn_down = QPushButton(" Bajar")
        btn_down.setIcon(qta.icon('mdi.chevron-down', color='#463a86'))
        btn_down.clicked.connect(self.move_down)
        btn_down.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                color: #463a86;
                border: 2px solid #c4bed8;
                padding: 6px 14px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        
        btn_remove = QPushButton(" Borrar")
        btn_remove.setIcon(qta.icon('mdi.delete', color='#463a86'))
        btn_remove.clicked.connect(self.remove_file)
        btn_remove.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                color: #463a86;
                border: 2px solid #c4bed8;
                padding: 6px 14px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        
        list_controls = QHBoxLayout()
        list_controls.setSpacing(10)
        list_controls.addWidget(btn_add)
        list_controls.addWidget(btn_up)
        list_controls.addWidget(btn_down)
        list_controls.addWidget(btn_remove)
        
        # Duration for images with stepper style
        dur_layout = QHBoxLayout()
        dur_label = QLabel(" Duración imágenes (seg):")
        dur_layout.addWidget(dur_label)
        
        self.dur_value = 5
        self.btn_dur_minus = QPushButton()
        self.btn_dur_minus.setIcon(qta.icon('mdi.minus', color='#463a86'))
        self.btn_dur_minus.setFixedSize(36, 36)
        self.btn_dur_minus.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                border: 2px solid #c4bed8;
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
        self.lbl_dur_value.setStyleSheet("background-color: #F8F6FA; border: 2px solid #c4bed8; border-radius: 4px; font-weight: bold; font-size: 16px;")
        
        self.btn_dur_plus = QPushButton()
        self.btn_dur_plus.setIcon(qta.icon('mdi.plus', color='#463a86'))
        self.btn_dur_plus.setFixedSize(36, 36)
        self.btn_dur_plus.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                border: 2px solid #c4bed8;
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
        
        # Output selection
        output_layout = QHBoxLayout()
        self.output_edit = QLineEdit()
        self.output_edit.setPlaceholderText("Ruta de salida (.ts)...")
        self.output_edit.setReadOnly(True)
        btn_browse_out = QPushButton(" Buscar")
        btn_browse_out.setIcon(qta.icon('mdi.folder-search', color='#463a86'))
        btn_browse_out.clicked.connect(self.browse_output)
        btn_browse_out.setStyleSheet("""
            QPushButton {
                background-color: #F0EDF5;
                color: #463a86;
                border: 2px solid #c4bed8;
                padding: 8px 16px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #e5e0f0;
            }
        """)
        output_layout.addWidget(QLabel("Salida: "))
        output_layout.addWidget(self.output_edit)
        output_layout.addWidget(btn_browse_out)
        
        # Log and progress with Console design
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setStyleSheet("""
            QTextEdit {
                background-color: #F8F6FA;
                color: #333333;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 13px;
                border: 2px solid #c4bed8;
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
                background-color: #463a86;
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
                background-color: #463a86;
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
        
        # Action buttons
        self.btn_convert = QPushButton(" Convertir a .TS")
        self.btn_convert.setIcon(qta.icon('mdi.movie-open-play', color='#FFFFFF'))
        self.btn_convert.clicked.connect(self.start_conversion)
        
        self.btn_cancel = QPushButton(" Cancelar")
        self.btn_cancel.setIcon(qta.icon('mdi.close', color='#FFFFFF'))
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
                item = QListWidgetItem()
                ext = os.path.splitext(f)[1].lower()
                is_image = ext in ['.png', '.jpg', '.jpeg', '.bmp']
                
                duration_str = ""
                try:
                    duration = MediaProcessor.get_media_duration(f)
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
                
                item.setText(f"{os.path.basename(f)}{duration_str}")
                item.setIcon(qta.icon("mdi.image" if is_image else "mdi.movie", color="#463a86"))
                item.setData(Qt.UserRole, f)
                self.file_list.addItem(item)
            
            # Auto-set output based on the first file if not set
            if self.file_list.count() > 0 and not self.output_edit.text():
                first_file = self.file_list.item(0).data(Qt.UserRole)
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
        items = [self.file_list.item(i).data(Qt.UserRole) for i in range(self.file_list.count())]
        output_file = self.output_edit.text()
        image_duration = self.dur_value
        
        self.log_text.clear()  # Limpiar el log antes de empezar
        self.btn_open_result.hide()
        self.btn_play_result.hide()
        
        if not items or not output_file:
            self.update_log("Error: Faltan archivos por seleccionar o ruta de salida.")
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
                self.update_log("Conversión cancelada: el archivo de salida ya existe y se decidió no sobrescribir.")
                return

        try:
            self.update_log("Iniciando procesamiento de secuencia mixta...")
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
            self.update_log(f"Error de validación: {str(ve)}")
        except Exception as e:
            self.update_log(f"Error inesperado: {str(e)}")

    def cancel_conversion(self):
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
        
        # Auto-scroll to bottom
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def conversion_finished(self, success, message):
        self.progress_ring.hide()
        self.btn_convert.setEnabled(True)
        self.btn_cancel.setEnabled(False)
        self.update_log(f"\n--- {'ÉXITO' if success else 'ERROR'} ---")
        self.update_log(message)
        
        if success:
            self.btn_open_result.show()
            self.btn_play_result.show()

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