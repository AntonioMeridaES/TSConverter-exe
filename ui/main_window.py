from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, 
                             QPushButton, QStackedWidget, QLabel, QHBoxLayout)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt
from ui.converter_view import ConverterView
from ui.carousel_view import CarouselView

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

    def init_ui(self):
        # Main widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Header/Navigation
        nav_layout = QHBoxLayout()
        self.btn_home = QPushButton("Inicio")
        self.btn_home.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        nav_layout.addWidget(self.btn_home)
        nav_layout.addStretch()
        
        # Stack
        self.stack = QStackedWidget()
        
        # Page 0: Home Menu
        home_widget = QWidget()
        home_layout = QVBoxLayout(home_widget)
        home_layout.setAlignment(Qt.AlignCenter)
        
        title = QLabel("Bienvenido a EKConverter v2.0.1")
        title.setStyleSheet("font-size: 32px; font-weight: bold; color: #5C2D91; margin-bottom: 20px;")
        title.setAlignment(Qt.AlignCenter)
        
        def go_to_convert():
            self.converter_view.reset_ui()
            self.stack.setCurrentIndex(1)
            
        btn_goto_convert = QPushButton("Transformar Video a .TS")
        btn_goto_convert.setMinimumSize(250, 50)
        btn_goto_convert.clicked.connect(go_to_convert)
        
        def go_to_carousel():
            self.carousel_view.reset_ui()
            self.stack.setCurrentIndex(2)
            
        btn_goto_carousel = QPushButton("Crear Carrusel .TS")
        btn_goto_carousel.setMinimumSize(250, 50)
        btn_goto_carousel.clicked.connect(go_to_carousel)
        
        home_layout.addWidget(title)
        home_layout.addWidget(btn_goto_convert)
        home_layout.addWidget(btn_goto_carousel)
        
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
                background-color: #5C2D91; /* Morado Oscuro */
                color: #FFFFFF; /* Texto blanco en botones */
                font-weight: bold;
                border: none;
                padding: 12px 24px;
                border-radius: 12px; /* Contornos muy redondeados */
            }
            QPushButton:hover {
                background-color: #8C54C5; /* Morado claro al pasar el ratón */
            }
            QPushButton:pressed {
                background-color: #441D6E; /* Más oscuro al presionar */
            }
            QPushButton:disabled {
                background-color: #D1C4E9; /* Morado muy claro apagado */
                color: #FFFFFF;
            }
            QLineEdit, QTextEdit, QListWidget, QSpinBox {
                background-color: #F8F6FA; /* Blanco ligeramente morado */
                color: #333333;
                border: 2px solid #E0D4EB;
                border-radius: 8px; /* Contornos redondeados */
                padding: 8px;
            }
            QLineEdit:focus, QTextEdit:focus, QListWidget:focus, QSpinBox:focus {
                border: 2px solid #8C54C5; /* Borde morado claro al enfocar */
            }
            QLabel {
                font-weight: bold;
                color: #5C2D91; /* Títulos en morado oscuro */
                background: transparent;
            }
            QProgressBar {
                border: 2px solid #E0D4EB;
                border-radius: 8px;
                text-align: center;
                background-color: #F8F6FA;
                color: #5C2D91;
                font-weight: bold;
            }
            QProgressBar::chunk {
                background-color: #8C54C5;
                border-radius: 6px;
            }
            QListWidget::item:selected {
                background-color: #8C54C5; /* Morado claro */
                color: #FFFFFF;
                border-radius: 4px;
            }
        """)
