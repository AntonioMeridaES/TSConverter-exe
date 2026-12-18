from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QPainter, QColor, QPen, QFont
from PyQt5.QtCore import Qt, QRectF

class ProgressRing(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(120, 120)
        self.setMaximumSize(120, 120)
        self._value = 0
        self._max = 100
        
    def setValue(self, value):
        self._value = value
        self.update()
        
    def setMaximum(self, max_val):
        self._max = max_val
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        width = self.width()
        height = self.height()
        
        # Calculate sizes
        thickness = 10
        rect = QRectF(thickness/2, thickness/2, width - thickness, height - thickness)
        
        # Draw background ring (Light purple/gray)
        bg_pen = QPen(QColor("#d7d3e6"), thickness)
        bg_pen.setCapStyle(Qt.RoundCap)
        painter.setPen(bg_pen)
        painter.drawArc(rect, 0, 360 * 16)
        
        # Draw progress ring (Lila oscuro #0E7490)
        if self._max > 0:
            span_angle = int((self._value / self._max) * 360 * 16)
            prog_pen = QPen(QColor("#0E7490"), thickness)
            prog_pen.setCapStyle(Qt.RoundCap)
            painter.setPen(prog_pen)
            # Starts at 90 degrees (12 o'clock) and goes clockwise (negative angle)
            painter.drawArc(rect, 90 * 16, -span_angle)
            
        # Draw text
        painter.setPen(QColor("#0E7490"))
        font = QFont("Segoe UI", 16, QFont.Bold)
        painter.setFont(font)
        
        if self._max > 0 and self._value >= 0:
            percentage = int((self._value / self._max) * 100)
            text = f"{percentage}%"
        else:
            text = "..." # Indeterminate
            
        painter.drawText(self.rect(), Qt.AlignCenter, text)

