import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from gui_views.main_window import MainWindow


def main():
    # HiDPI scaling — MUST be set before QApplication is created
    os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "1"
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    # Set AppUserModelID for taskbar icon consistency on Windows.
    # En algunos Windows 7 legacy/virtualizados, ctypes puede fallar.
    # No es crítico para el funcionamiento de la aplicación, así que lo protegemos.
    if os.name == 'nt':
        try:
            import ctypes
            myappid = u'antoniomerida.tsconverter.v2'
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
        except Exception:
            pass

    app = QApplication(sys.argv)
    
    # Set global style options
    app.setStyle("Fusion")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()