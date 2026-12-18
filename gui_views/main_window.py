import os
import sys
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QStackedWidget, QLabel, QFrame
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt, QSize
from gui_views.icon_helper import qta
from gui_views.converter_view import ConverterView
from gui_views.carousel_view import CarouselView


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TSConverter v2.0.1")

        base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))
        icon_path = os.path.join(base_path, "icon.png")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))

        self.resize(1020, 720)
        self.init_ui()

    def check_for_updates(self):
        return

    def show_update_message(self, version, url):
        msg = f'Nueva versión disponible ({version}): <a href="{url}" style="color: #0891B2; text-decoration: underline;">Descargar</a>'
        self.update_msg_label.setText(msg)
        self.update_msg_label.show()

    def init_ui(self):
        central_widget = QWidget()
        central_widget.setStyleSheet("background-color: #F8FAFC;")
        self.setCentralWidget(central_widget)

        root_layout = QHBoxLayout(central_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # Barra lateral izquierda oscura (nueva distribución)
        sidebar = QFrame()
        sidebar.setFixedWidth(230)
        sidebar.setStyleSheet("""
            QFrame {
                background-color: #0F172A;
                border-right: 1px solid #1E293B;
            }
        """)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(18, 24, 18, 20)
        sidebar_layout.setSpacing(10)

        brand_title = QLabel("TSConverter")
        brand_title.setStyleSheet("font-size: 20px; font-weight: bold; color: #22D3EE; border: none;")
        brand_sub = QLabel("v2.0.1 · MPEG-TS Studio")
        brand_sub.setStyleSheet("font-size: 12px; color: #94A3B8; margin-bottom: 18px; border: none;")
        sidebar_layout.addWidget(brand_title)
        sidebar_layout.addWidget(brand_sub)

        nav_btn_style = """
            QPushButton {
                background-color: transparent;
                color: #CBD5E1;
                border: 1px solid transparent;
                border-radius: 10px;
                padding: 11px 14px;
                text-align: left;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1E293B;
                color: #F8FAFC;
                border: 1px solid #334155;
            }
        """

        self.btn_home = QPushButton("  Panel Principal")
        self.btn_home.setIcon(qta.icon('mdi.view-dashboard-outline', color='#22D3EE'))
        self.btn_home.setIconSize(QSize(18, 18))
        self.btn_home.setStyleSheet(nav_btn_style)
        self.btn_home.clicked.connect(lambda: self.stack.setCurrentIndex(0))

        self.btn_nav_convert = QPushButton("  Conversor Mixto")
        self.btn_nav_convert.setIcon(qta.icon('mdi.filmstrip-box-multiple', color='#22D3EE'))
        self.btn_nav_convert.setIconSize(QSize(18, 18))
        self.btn_nav_convert.setStyleSheet(nav_btn_style)
        self.btn_nav_convert.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        self.btn_nav_carousel = QPushButton("  Carrusel Audio+Img")
        self.btn_nav_carousel.setIcon(qta.icon('mdi.image-multiple-outline', color='#22D3EE'))
        self.btn_nav_carousel.setIconSize(QSize(18, 18))
        self.btn_nav_carousel.setStyleSheet(nav_btn_style)
        self.btn_nav_carousel.clicked.connect(lambda: self.stack.setCurrentIndex(2))

        sidebar_layout.addWidget(self.btn_home)
        sidebar_layout.addWidget(self.btn_nav_convert)
        sidebar_layout.addWidget(self.btn_nav_carousel)
        sidebar_layout.addStretch()

        spec_badge = QLabel("Salida estándar\n1080p · H.264 CBR · AAC")
        spec_badge.setStyleSheet("""
            font-size: 11px;
            color: #94A3B8;
            background-color: #1E293B;
            padding: 10px 12px;
            border-radius: 8px;
            border: 1px solid #334155;
        """)
        sidebar_layout.addWidget(spec_badge)

        # Área principal derecha
        self.stack = QStackedWidget()

        # Página 0: Dashboard horizontal en 2 tarjetas
        home_widget = QWidget()
        home_layout = QVBoxLayout(home_widget)
        home_layout.setContentsMargins(36, 36, 36, 36)
        home_layout.setSpacing(20)

        hero_title = QLabel("Conversión Multimedia a MPEG-TS")
        hero_title.setStyleSheet("font-size: 28px; font-weight: bold; color: #0F172A;")
        hero_sub = QLabel(
            "Prepara flujos de transporte (.ts) listos para emisión y reproducción profesional "
            "mediante FFmpeg, arrastrando tus archivos directamente."
        )
        hero_sub.setWordWrap(True)
        hero_sub.setStyleSheet("font-size: 14px; color: #475569; margin-bottom: 10px;")

        self.update_msg_label = QLabel()
        self.update_msg_label.setStyleSheet(
            "font-size: 13px; font-weight: bold; color: #0E7490; background-color: #ECFEFF; "
            "padding: 10px; border-radius: 8px; border: 1px solid #06B6D4;"
        )
        self.update_msg_label.setOpenExternalLinks(True)
        self.update_msg_label.hide()

        cards_row = QHBoxLayout()
        cards_row.setSpacing(20)

        card_style = """
            QFrame {
                background-color: #FFFFFF;
                border: 1px solid #CBD5E1;
                border-radius: 14px;
            }
        """
        action_btn_style = """
            QPushButton {
                background-color: #0E7490;
                color: #FFFFFF;
                border: none;
                border-radius: 10px;
                padding: 12px 18px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0891B2;
            }
        """

        card_convert = QFrame()
        card_convert.setStyleSheet(card_style)
        c1_layout = QVBoxLayout(card_convert)
        c1_layout.setContentsMargins(24, 24, 24, 24)
        c1_layout.setSpacing(12)
        c1_title = QLabel("Vídeos + Imágenes a .TS")
        c1_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #0F172A; border: none;")
        c1_desc = QLabel(
            "Combina múltiples clips de vídeo y capturas en una única secuencia .ts "
            "a 1080p con tasa de bits constante."
        )
        c1_desc.setWordWrap(True)
        c1_desc.setStyleSheet("font-size: 13px; color: #475569; border: none;")
        btn_convert = QPushButton("Abrir Conversor")
        btn_convert.setStyleSheet(action_btn_style)
        btn_convert.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        c1_layout.addWidget(c1_title)
        c1_layout.addWidget(c1_desc)
        c1_layout.addStretch()
        c1_layout.addWidget(btn_convert)

        card_carousel = QFrame()
        card_carousel.setStyleSheet(card_style)
        c2_layout = QVBoxLayout(card_carousel)
        c2_layout.setContentsMargins(24, 24, 24, 24)
        c2_layout.setSpacing(12)
        c2_title = QLabel("Carrusel Audio + Imágenes")
        c2_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #0F172A; border: none;")
        c2_desc = QLabel(
            "Genera un carrusel visual sincronizado con pista de audio de fondo "
            "exportado directamente a formato MPEG-TS."
        )
        c2_desc.setWordWrap(True)
        c2_desc.setStyleSheet("font-size: 13px; color: #475569; border: none;")
        btn_carousel = QPushButton("Abrir Carrusel")
        btn_carousel.setStyleSheet(action_btn_style)
        btn_carousel.clicked.connect(lambda: self.stack.setCurrentIndex(2))
        c2_layout.addWidget(c2_title)
        c2_layout.addWidget(c2_desc)
        c2_layout.addStretch()
        c2_layout.addWidget(btn_carousel)

        cards_row.addWidget(card_convert)
        cards_row.addWidget(card_carousel)

        home_layout.addWidget(hero_title)
        home_layout.addWidget(hero_sub)
        home_layout.addWidget(self.update_msg_label)
        home_layout.addLayout(cards_row)
        home_layout.addStretch()

        self.converter_view = ConverterView()
        self.carousel_view = CarouselView()

        self.stack.addWidget(home_widget)
        self.stack.addWidget(self.converter_view)
        self.stack.addWidget(self.carousel_view)

        root_layout.addWidget(sidebar)
        root_layout.addWidget(self.stack, 1)
