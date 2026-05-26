import pytest
import sys
import os

# Ensure the core/ui modules can be imported
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt5.QtWidgets import QApplication
from gui_views.main_window import MainWindow

def test_mainwindow_instantiation(qtbot, mocker):
    # Mock any potentially problematic initializations if needed
    # For instance, if main_window uses QSettings or checks for paths, we mock them
    mocker.patch('gui_views.main_window.MainWindow.check_for_updates')
    
    # Try to instantiate the MainWindow
    try:
        window = MainWindow()
        qtbot.addWidget(window)
        # Verify the window object exists and has title
        assert window is not None
        assert window.windowTitle() != ""
    except Exception as e:
        pytest.fail(f"La ventana principal fallÃ³ al instanciarse: {str(e)}")

def test_drag_drop_list_widget(qtbot):
    from gui_views.drag_drop_list import DragDropListWidget
    from PyQt5.QtCore import QMimeData, QUrl
    from PyQt5.QtGui import QDragEnterEvent, QDropEvent
    
    widget = DragDropListWidget(allowed_extensions=['.mp4', '.png'])
    qtbot.addWidget(widget)
    
    assert widget.acceptDrops() is True
    assert widget.allowed_extensions == ['.mp4', '.png']

def test_carousel_view_audio_drag_drop(qtbot):
    from gui_views.carousel_view import CarouselView
    view = CarouselView()
    qtbot.addWidget(view)
    
    # Simulate dropping files
    files = ['img1.png', 'song.mp3', 'img2.jpg']
    view.handle_files_dropped(files)
    
    # Check that images were added to the list widget
    assert view.img_list.count() == 2
    assert view.img_list.item(0).text() == 'img1.png'
    assert view.img_list.item(1).text() == 'img2.jpg'
    
    # Check that paths are correctly stored in UserRole
    from PyQt5.QtCore import Qt
    assert view.img_list.item(0).data(Qt.UserRole) == 'img1.png'
    assert view.img_list.item(1).data(Qt.UserRole) == 'img2.jpg'
    
    # Check that audio file was set in the edit field
    assert view.audio_edit.text() == 'song.mp3'


