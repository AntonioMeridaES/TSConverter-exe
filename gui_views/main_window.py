from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, 
                             QPushButton, QStackedWidget, QLabel, QHBoxLayout)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt, QSize
from gui_views.icon_helper import qta
from gui_views.converter_view import ConverterView
from gui_views.carousel_view import CarouselView

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("EKConverter v2.0.1")
        
        # Path resolution for PyInstaller
        import os, sys
        base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))
        icon_path = os.path.join(base_path, "icon.png")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
            
        self.resize(900, 700)
        self.init_ui()
        self.check_for_updates()

    def check_for_updates(self):
        from app_core.update_checker import UpdateCheckerThread
        # Usamos la URL proporcionada
        self.update_checker = UpdateCheckerThread("2.0.1", "https://www.ek.plus/sw/ek-converter/")
        self.update_checker.update_available.connect(self.show_update_message)
        self.update_checker.start()

    def show_update_message(self, version, url):
        msg = f'¡Hay una nueva versión disponible ({version})! <a href="{url}" style="color: #d9534f; text-decoration: underline;">Haz clic aquí para descargarla</a>'
        self.update_msg_label.setText(msg)
        self.update_msg_label.show()

    def init_ui(self):
        # Main widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Header/Navigation
        nav_layout = QHBoxLayout()
        nav_layout.setContentsMargins(20, 10, 20, 0)
        self.btn_home = QPushButton(" Inicio")
        self.btn_home.setIcon(qta.icon('mdi.home', color='#463a86'))
        self.btn_home.setIconSize(QSize(20, 20))
        self.btn_home.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        self.btn_home.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #463a86;
                border: 2px solid #c4bed8;
                padding: 8px 16px;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #F8F6FA;
                border: 2px solid #9e93c1;
            }
        """)
        nav_layout.addWidget(self.btn_home)
        nav_layout.addStretch()
        
        # Stack
        self.stack = QStackedWidget()
        
        # Page 0: Home Menu
        home_widget = QWidget()
        home_layout = QVBoxLayout(home_widget)
        home_layout.setAlignment(Qt.AlignCenter)
        home_layout.setSpacing(15)
        
        title = QLabel("EKConverter_v2.0.1")
        title.setStyleSheet("font-size: 38px; font-weight: bold; color: #463a86; margin-bottom: 5px;")
        title.setAlignment(Qt.AlignCenter)
        
        subtitle = QLabel("Conversión multimedia profesional a Transport Stream (.TS)")
        subtitle.setStyleSheet("font-size: 16px; font-weight: normal; color: #8c82b5; margin-bottom: 30px;")
        subtitle.setAlignment(Qt.AlignCenter)
        
        self.update_msg_label = QLabel()
        self.update_msg_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #d9534f; margin-bottom: 20px; background-color: #fdf2f2; padding: 10px; border-radius: 8px; border: 1px solid #d9534f;")
        self.update_msg_label.setAlignment(Qt.AlignCenter)
        self.update_msg_label.setOpenExternalLinks(True)
        self.update_msg_label.hide()
        
        def go_to_convert():
            self.converter_view.reset_ui()
            self.stack.setCurrentIndex(1)
            
        btn_goto_convert = QPushButton(" Transformar Video a .TS")
        btn_goto_convert.setIcon(qta.icon('mdi.movie-open-play', color='#FFFFFF'))
        btn_goto_convert.setIconSize(QSize(24, 24))
        btn_goto_convert.setMinimumSize(320, 60)
        btn_goto_convert.setStyleSheet("""
            QPushButton {
                font-size: 16px;
                padding: 15px;
            }
        """)
        btn_goto_convert.clicked.connect(go_to_convert)
        
        def go_to_carousel():
            self.carousel_view.reset_ui()
            self.stack.setCurrentIndex(2)
            
        btn_goto_carousel = QPushButton(" Crear Carrusel .TS")
        btn_goto_carousel.setIcon(qta.icon('mdi.view-carousel', color='#FFFFFF'))
        btn_goto_carousel.setIconSize(QSize(24, 24))
        btn_goto_carousel.setMinimumSize(320, 60)
        btn_goto_carousel.setStyleSheet("""
            QPushButton {
                font-size: 16px;
                padding: 15px;
            }
        """)
        btn_goto_carousel.clicked.connect(go_to_carousel)
        
        home_layout.addStretch()
        home_layout.addWidget(title)
        home_layout.addWidget(subtitle)
        home_layout.addWidget(self.update_msg_label)
        home_layout.addWidget(btn_goto_convert)
        home_layout.addWidget(btn_goto_carousel)
        home_layout.addStretch()
        
        # Page 1: Converter
        self.converter_view = ConverterView()
        
        # Page 2: Carousel
        self.carousel_view = CarouselView()
        
        self.stack.addWidget(home_widget)
        self.stack.addWidget(self.converter_view)
        self.stack.addWidget(self.carousel_view)
        
        main_layout.addLayout(nav_layout)
        main_layout.addWidget(self.stack)

        # Apply a modern stylesheet
        self.setStyleSheet("""
            QWidget {
                background-color: #FFFFFF; /* Blanco */
                color: #333333; /* Texto oscuro para buena lectura */
                font-family: 'Segoe UI', Helvetica, Arial, sans-serif;
                font-size: 14px;
            }
            QPushButton {
                background-color: #463a86; /* Lila Oscuro */
                color: #FFFFFF; /* Texto blanco en botones */
                font-weight: bold;
                border: none;
                padding: 12px 24px;
                border-radius: 12px; /* Contornos muy redondeados */
            }
            QPushButton:hover {
                background-color: #9e93c1; /* Lila Clarito */
            }
            QPushButton:pressed {
                background-color: #332a63; /* Lila muy oscuro al presionar */
            }
            QPushButton:disabled {
                background-color: #d7d3e6; /* Lila apagado */
                color: #FFFFFF;
            }
            QLineEdit, QTextEdit, QListWidget, QSpinBox {
                background-color: #F8F6FA; /* Blanco ligeramente morado */
                color: #333333;
                border: 2px solid #c4bed8; /* Borde lila suave */
                border-radius: 8px; /* Contornos redondeados */
                padding: 8px;
            }
            QLineEdit:focus, QTextEdit:focus, QListWidget:focus, QSpinBox:focus {
                border: 2px solid #9e93c1; /* Borde lila claro al enfocar */
            }
            QLabel {
                font-weight: bold;
                color: #463a86; /* Títulos en lila oscuro */
                background: transparent;
            }
            QProgressBar {
                border: 2px solid #c4bed8;
                border-radius: 8px;
                text-align: center;
                background-color: #F8F6FA;
                color: #463a86;
                font-weight: bold;
            }
            QProgressBar::chunk {
                background-color: #9e93c1;
                border-radius: 6px;
            }
            QListWidget::item {
                padding: 8px;
                border-radius: 6px;
                margin-bottom: 2px;
                background-color: transparent;
            }
            QListWidget::item:hover {
                background-color: #F0EDF5;
                color: #463a86;
            }
            QListWidget::item:selected {
                background-color: #9e93c1;
                color: #FFFFFF;
            }
            QScrollBar:vertical {
                border: none;
                background: #F8F6FA;
                width: 10px;
                margin: 0px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #c4bed8;
                min-height: 20px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical:hover {
                background: #9e93c1;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                border: none;
                background: none;
                height: 0px;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: none;
            }
            
            QScrollBar:horizontal {
                border: none;
                background: #F8F6FA;
                height: 10px;
                margin: 0px;
                border-radius: 5px;
            }
            QScrollBar::handle:horizontal {
                background: #c4bed8;
                min-width: 20px;
                border-radius: 5px;
            }
            QScrollBar::handle:horizontal:hover {
                background: #9e93c1;
            }
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
                border: none;
                background: none;
                width: 0px;
            }
            QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {
                background: none;
            }
        """)

