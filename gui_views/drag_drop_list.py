import os
from PyQt5.QtWidgets import QListWidget
from PyQt5.QtCore import Qt, pyqtSignal

class DragDropListWidget(QListWidget):
    filesDropped = pyqtSignal(list)

    def __init__(self, parent=None, allowed_extensions=None):
        super().__init__(parent)
        self.setAcceptDrops(True)
        # Standardize extensions to lowercase with leading dots
        self.allowed_extensions = [ext.lower() for ext in allowed_extensions] if allowed_extensions else []

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragMoveEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            urls = event.mimeData().urls()
            files = []
            for url in urls:
                file_path = url.toLocalFile()
                if os.path.isfile(file_path):
                    ext = os.path.splitext(file_path)[1].lower()
                    if not self.allowed_extensions or ext in self.allowed_extensions:
                        # Use forward slashes for cross-platform paths
                        files.append(file_path.replace('\\', '/'))
            
            if files:
                self.filesDropped.emit(files)
        else:
            event.ignore()

