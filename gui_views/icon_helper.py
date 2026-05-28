"""
icon_helper.py — Unified icon interface for all views.

Objetivo:
- Mostrar los mismos iconos en Windows moderno, Windows 7 Legacy y macOS.
- Evitar depender de fuentes externas de QtAwesome en entornos Legacy.
- Mantener la misma interfaz de uso: qta.icon('mdi.home', color='#463a86').

Este helper dibuja iconos vectoriales simples con QPainter.
Así evitamos diferencias entre versiones por carga de fuentes, recursos o plugins.
"""

from PyQt5.QtCore import QPoint, QRectF, Qt
from PyQt5.QtGui import (
    QBrush,
    QColor,
    QIcon,
    QPainter,
    QPainterPath,
    QPen,
    QPixmap,
    QPolygon,
)


def _get_color(kwargs, default="#463a86"):
    color_value = kwargs.get("color", default)

    try:
        color = QColor(color_value)
        if color.isValid():
            return color
    except Exception:
        pass

    return QColor(default)


def _create_pixmap(size=24):
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.transparent)
    return pixmap


def _standard_pen(color, width=2):
    pen = QPen(color, width)
    pen.setCapStyle(Qt.RoundCap)
    pen.setJoinStyle(Qt.RoundJoin)
    return pen


def _draw_plus(painter, color):
    painter.setPen(_standard_pen(color, 3))
    painter.drawLine(12, 6, 12, 18)
    painter.drawLine(6, 12, 18, 12)


def _draw_minus(painter, color):
    painter.setPen(_standard_pen(color, 3))
    painter.drawLine(6, 12, 18, 12)


def _draw_close(painter, color):
    painter.setPen(_standard_pen(color, 3))
    painter.drawLine(7, 7, 17, 17)
    painter.drawLine(17, 7, 7, 17)


def _draw_chevron_up(painter, color):
    painter.setPen(_standard_pen(color, 3))
    painter.drawLine(7, 15, 12, 9)
    painter.drawLine(12, 9, 17, 15)


def _draw_chevron_down(painter, color):
    painter.setPen(_standard_pen(color, 3))
    painter.drawLine(7, 9, 12, 15)
    painter.drawLine(12, 15, 17, 9)


def _draw_play(painter, color):
    painter.setPen(Qt.NoPen)
    painter.setBrush(QBrush(color))

    polygon = QPolygon([
        QPoint(8, 6),
        QPoint(18, 12),
        QPoint(8, 18),
    ])

    painter.drawPolygon(polygon)


def _draw_home(painter, color):
    painter.setPen(_standard_pen(color, 2))
    painter.setBrush(Qt.NoBrush)

    roof = QPolygon([
        QPoint(4, 12),
        QPoint(12, 5),
        QPoint(20, 12),
    ])

    painter.drawPolyline(roof)

    # House body
    painter.drawRect(7, 12, 10, 8)

    # Door
    painter.drawLine(11, 20, 11, 16)
    painter.drawLine(13, 20, 13, 16)


def _folder_path():
    path = QPainterPath()
    path.moveTo(4, 8)
    path.lineTo(9, 8)
    path.lineTo(11, 10)
    path.lineTo(20, 10)
    path.lineTo(20, 19)
    path.lineTo(4, 19)
    path.closeSubpath()
    return path


def _draw_folder_open(painter, color):
    painter.setPen(_standard_pen(color, 2))
    painter.setBrush(Qt.NoBrush)

    # Back folder
    painter.drawPath(_folder_path())

    # Open front flap
    front = QPainterPath()
    front.moveTo(4, 12)
    front.lineTo(20, 12)
    front.lineTo(17, 20)
    front.lineTo(4, 20)
    front.closeSubpath()
    painter.drawPath(front)


def _draw_folder_search(painter, color):
    _draw_folder_open(painter, color)

    painter.setPen(_standard_pen(color, 2))
    painter.setBrush(Qt.NoBrush)
    painter.drawEllipse(QRectF(13, 13, 5, 5))
    painter.drawLine(17, 17, 20, 20)


def _draw_delete(painter, color):
    painter.setPen(_standard_pen(color, 2))
    painter.setBrush(Qt.NoBrush)

    # Lid
    painter.drawLine(7, 8, 17, 8)
    painter.drawLine(10, 6, 14, 6)

    # Bin body
    painter.drawRect(8, 10, 8, 10)

    # Inner lines
    painter.drawLine(10, 12, 10, 18)
    painter.drawLine(12, 12, 12, 18)
    painter.drawLine(14, 12, 14, 18)


def _draw_image(painter, color):
    painter.setPen(_standard_pen(color, 2))
    painter.setBrush(Qt.NoBrush)

    painter.drawRect(5, 6, 14, 12)

    # Sun
    painter.drawEllipse(QRectF(14, 8, 2.8, 2.8))

    # Mountains
    painter.drawLine(6, 17, 10, 13)
    painter.drawLine(10, 13, 13, 16)
    painter.drawLine(13, 16, 16, 12)
    painter.drawLine(16, 12, 19, 16)


def _draw_movie(painter, color):
    painter.setPen(_standard_pen(color, 2))
    painter.setBrush(Qt.NoBrush)

    painter.drawRect(5, 7, 14, 10)

    # Film divisions
    painter.drawLine(8, 7, 8, 17)
    painter.drawLine(16, 7, 16, 17)

    # Play symbol
    painter.setPen(Qt.NoPen)
    painter.setBrush(QBrush(color))

    polygon = QPolygon([
        QPoint(11, 10),
        QPoint(15, 12),
        QPoint(11, 14),
    ])

    painter.drawPolygon(polygon)


def _draw_movie_play(painter, color):
    painter.setPen(_standard_pen(color, 2))
    painter.setBrush(Qt.NoBrush)

    # Screen
    painter.drawRect(5, 6, 14, 12)

    # Play triangle
    painter.setPen(Qt.NoPen)
    painter.setBrush(QBrush(color))

    polygon = QPolygon([
        QPoint(10, 9),
        QPoint(16, 12),
        QPoint(10, 15),
    ])

    painter.drawPolygon(polygon)


def _draw_carousel(painter, color):
    painter.setPen(_standard_pen(color, 2))
    painter.setBrush(Qt.NoBrush)

    # Three cards/slides
    painter.drawRect(4, 9, 6, 8)
    painter.drawRect(9, 7, 6, 10)
    painter.drawRect(14, 9, 6, 8)

    # Bottom baseline
    painter.drawLine(7, 20, 17, 20)


def _draw_generic(painter, color):
    painter.setPen(Qt.NoPen)
    painter.setBrush(QBrush(color))
    painter.drawEllipse(QRectF(9, 9, 6, 6))


def _draw_icon(name, painter, color):
    if name in ("mdi.home", "fa.home", "fa5s.home"):
        _draw_home(painter, color)

    elif name in ("mdi.plus", "fa.plus", "fa5s.plus"):
        _draw_plus(painter, color)

    elif name in ("mdi.minus", "fa.minus", "fa5s.minus"):
        _draw_minus(painter, color)

    elif name in ("mdi.close", "fa.close", "fa.times", "fa5s.times"):
        _draw_close(painter, color)

    elif name in ("mdi.chevron-up", "fa.chevron-up", "fa5s.chevron-up"):
        _draw_chevron_up(painter, color)

    elif name in ("mdi.chevron-down", "fa.chevron-down", "fa5s.chevron-down"):
        _draw_chevron_down(painter, color)

    elif name in ("mdi.delete", "fa.trash", "fa5s.trash", "fa.trash-o"):
        _draw_delete(painter, color)

    elif name in ("mdi.folder-open", "fa.folder-open", "fa5s.folder-open"):
        _draw_folder_open(painter, color)

    elif name in ("mdi.folder-search", "fa.search", "fa5s.search"):
        _draw_folder_search(painter, color)

    elif name in ("mdi.play", "fa.play", "fa5s.play"):
        _draw_play(painter, color)

    elif name in ("mdi.movie-open-play", "fa.film", "fa5s.film"):
        _draw_movie_play(painter, color)

    elif name in ("mdi.movie",):
        _draw_movie(painter, color)

    elif name in ("mdi.image", "fa.image", "fa5s.image", "fa.picture-o"):
        _draw_image(painter, color)

    elif name in ("mdi.view-carousel",):
        _draw_carousel(painter, color)

    else:
        _draw_generic(painter, color)


def _make_icon(name, **kwargs):
    color = _get_color(kwargs)

    pixmap = _create_pixmap(24)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.Antialiasing)

    try:
        _draw_icon(name, painter, color)
    finally:
        painter.end()

    return QIcon(pixmap)


class _QtaCompat:
    """
    Compatibilidad con la API usada en las vistas:
        qta.icon('mdi.home', color='#463a86')

    Aunque el nombre sea qta, no dependemos de QtAwesome.
    Esto garantiza iconos iguales en Modern, Legacy y macOS.
    """

    @staticmethod
    def icon(name, **kwargs):
        return _make_icon(name, **kwargs)


qta = _QtaCompat()