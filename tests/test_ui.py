import pytest
import sys
import os

# Ensure the core/ui modules can be imported
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt5.QtWidgets import QApplication
from ui.main_window import MainWindow

def test_mainwindow_instantiation(qtbot, mocker):
    # Mock any potentially problematic initializations if needed
    # For instance, if main_window uses QSettings or checks for paths, we mock them
    
    # Try to instantiate the MainWindow
    try:
        window = MainWindow()
        qtbot.addWidget(window)
        # Verify the window object exists and has title
        assert window is not None
        assert window.windowTitle() != ""
    except Exception as e:
        pytest.fail(f"La ventana principal falló al instanciarse: {str(e)}")
