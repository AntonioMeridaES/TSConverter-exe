"""
icon_helper.py — Unified icon interface for all views.

- Modern build: uses qtawesome when available.
- Legacy build: tries qtawesome first, including alternative icon names.
- If qtawesome cannot load its fonts/resources correctly, it falls back to
  simple QPainter icons so buttons are never left blank.

This file is intentionally defensive because legacy Windows environments can
load PyQt5 correctly while failing to load third-party icon fonts.
"""

try:
    import qtawesome as _qta_real
except Exception:
    _qta_real = None

from PyQt5.QtCore import QPoint, QRectF, Qt
from PyQt5.QtGui import QBrush, QColor, QIcon, QPainter, QPen, QPixmap, QPolygon


# Alternative QtAwesome icon names.
# First item is always the original name requested by the view.
# The rest are fallbacks using FontAwesome sets that may work better in Legacy.
_QTA_ALIASES = {
    "mdi.home": [
        "mdi.home",
        "fa.home",
        "fa5s.home",
    ],
    "mdi.plus": [
        "mdi.plus",
        "fa.plus",
        "fa5s.plus",
    ],
    "mdi.minus": [
        "mdi.minus",
        "fa.minus",
        "fa5s.minus",
    ],
    "mdi.close": [
        "mdi.close",
        "fa.close",
        "fa.times",
        "fa5s.times",
    ],
    "mdi.chevron-up": [
        "mdi.chevron-up",
        "fa.chevron-up",
        "fa5s.chevron-up",
    ],
    "mdi.chevron-down": [
        "mdi.chevron-down",
        "fa.chevron-down",
        "fa5s.chevron-down",
    ],
    "mdi.delete": [
        "mdi.delete",
        "fa.trash",
        "fa5s.trash",
        "fa.trash-o",
    ],
    "mdi.folder-search": [
        "mdi.folder-search",
        "fa.search",
        "fa5s.search",
        "fa.folder-open",
        "fa5s.folder-open",
    ],
    "mdi.folder-open": [
        "mdi.folder-open",
        "fa.folder-open",
        "fa5s.folder-open",
        "fa.folder",
        "fa5s.folder",
    ],
    "mdi.play": [
        "mdi.play",
        "fa.play",
        "fa5s.play",
    ],
    "mdi.movie-open-play": [
        "mdi.movie-open-play",
        "fa.film",
        "fa5s.film",
        "fa.play-circle",
        "fa5s.play-circle",
    ],
    "mdi.view-carousel": [
        "mdi.view-carousel",
        "fa.clone",
        "fa5s.clone",
        "fa.images",
        "fa5s.images",
    ],
    "mdi.image": [
        "mdi.image",
        "fa.image",
        "fa5s.image",
        "fa.picture-o",
    ],
    "mdi.movie": [
        "mdi.movie",
        "fa.film",
        "fa5s.film",
    ],
}


def _color_from_kwargs(kwargs):
    color = kwargs.get("color", "#463a86")
    try:
        return QColor(color)
    except Exception:
        return QColor("#463a86")


def _draw_plus(painter, color):
    pen = QPen(color, 3)
    pen.setCapStyle(Qt.RoundCap)
    painter.setPen(pen)
    painter.drawLine(12, 6, 12, 18)
    painter.drawLine(6, 12, 18, 12)


def _draw_minus(painter, color):
    pen = QPen(color, 3)
    pen.setCapStyle(Qt.RoundCap)
    painter.setPen(pen)
    painter.drawLine(6, 12, 18, 12)


def _draw_close(painter, color):
    pen = QPen(color, 3)
    pen.setCapStyle(Qt.RoundCap)
    painter.setPen(pen)
    painter.drawLine(7, 7, 17, 17)
    painter.drawLine(17, 7, 7, 17)


def _draw_chevron_up(painter, color):
    pen = QPen(color, 3)
    pen.setCapStyle(Qt.RoundCap)
    pen.setJoinStyle(Qt.RoundJoin)
    painter.setPen(pen)
    painter.drawLine(7, 15, 12, 9)
    painter.drawLine(12, 9, 17, 15)


def _draw_chevron_down(painter, color):
    pen = QPen(color, 3)
    pen.setCapStyle(Qt.RoundCap)
    pen.setJoinStyle(Qt.RoundJoin)
    painter.setPen(pen)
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
    pen = QPen(color, 2)
    pen.setJoinStyle(Qt.RoundJoin)
    painter.setPen(pen)
    painter.setBrush(Qt.NoBrush)

    roof = QPolygon([
        QPoint(5, 12),
        QPoint(12, 6),
        QPoint(19, 12),
    ])
    painter.drawPolyline(roof)

    painter.drawRect(7, 12, 10, 8)
    painter.drawLine(11, 20, 11, 16)
    painter.drawLine(13, 20, 13, 16)


def _folder_path():
    from PyQt5.QtGui import QPainterPath

    path = QPainterPath()
    path.moveTo(4, 8)
    path.lineTo(9, 8)
    path.lineTo(11, 10)
    path.lineTo(20, 10)
    path.lineTo(20, 19)
    path.lineTo(4, 19)
    path.closeSubpath()
    return path


def _draw_folder(painter, color, search=False):
    pen = QPen(color, 2)
    pen.setJoinStyle(Qt.RoundJoin)
    painter.setPen(pen)
    painter.setBrush(Qt.NoBrush)

    painter.drawPath(_folder_path())

    if search:
        painter.drawEllipse(QRectF(13, 13, 5, 5))
        painter.drawLine(17, 17, 20, 20)


def _draw_delete(painter, color):
    pen = QPen(color, 2)
    painter.setPen(pen)
    painter.setBrush(Qt.NoBrush)

    painter.drawLine(8, 8, 16, 8)
    painter.drawLine(10, 6, 14, 6)
    painter.drawRect(8, 10, 8, 10)
    painter.drawLine(10, 12, 10, 18)
    painter.drawLine(12, 12, 12, 18)
    painter.drawLine(14, 12, 14, 18)


def _draw_image(painter, color):
    pen = QPen(color, 2)
    painter.setPen(pen)
    painter.setBrush(Qt.NoBrush)

    painter.drawRect(5, 6, 14, 12)
    painter.drawEllipse(QRectF(14, 8, 2.5, 2.5))
    painter.drawLine(6, 17, 10, 13)
    painter.drawLine(10, 13, 13, 16)
    painter.drawLine(13, 16, 16, 12)
    painter.drawLine(16, 12, 19, 16)


def _draw_movie(painter, color):
    pen = QPen(color, 2)
    painter.setPen(pen)
    painter.setBrush(Qt.NoBrush)

    painter.drawRect(5, 7, 14, 10)
    painter.drawLine(8, 7, 8, 17)
    painter.drawLine(16, 7, 16, 17)

    painter.setBrush(QBrush(color))
    polygon = QPolygon([
        QPoint(11, 10),
        QPoint(15, 12),
        QPoint(11, 14),
    ])
    painter.drawPolygon(polygon)


def _draw_carousel(painter, color):
    pen = QPen(color, 2)
    painter.setPen(pen)
    painter.setBrush(Qt.NoBrush)

    painter.drawRect(5, 8, 7, 8)
    painter.drawRect(12, 6, 7, 12)
    painter.drawLine(8, 19, 16, 19)


def _fallback_icon(name, **kwargs):
    color = _color_from_kwargs(kwargs)

    pixmap = QPixmap(24, 24)
    pixmap.fill(Qt.transparent)

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.Antialiasing)

    try:
        if name in ("mdi.plus", "fa.plus", "fa5s.plus"):
            _draw_plus(painter, color)
        elif name in ("mdi.minus", "fa.minus", "fa5s.minus"):
            _draw_minus(painter, color)
        elif name in ("mdi.close", "fa.close", "fa.times", "fa5s.times"):
            _draw_close(painter, color)
        elif name in ("mdi.chevron-up", "fa.chevron-up", "fa5s.chevron-up"):
            _draw_chevron_up(painter, color)
        elif name in ("mdi.chevron-down", "fa.chevron-down", "fa5s.chevron-down"):
            _draw_chevron_down(painter, color)
        elif name in ("mdi.play", "fa.play", "fa5s.play"):
            _draw_play(painter, color)
        elif name in ("mdi.home", "fa.home", "fa5s.home"):
            _draw_home(painter, color)
        elif name in ("mdi.folder-open", "fa.folder-open", "fa5s.folder-open", "fa.folder", "fa5s.folder"):
            _draw_folder(painter, color, search=False)
        elif name in ("mdi.folder-search", "fa.search", "fa5s.search"):
            _draw_folder(painter, color, search=True)
        elif name in ("mdi.delete", "fa.trash", "fa5s.trash", "fa.trash-o"):
            _draw_delete(painter, color)
        elif name in ("mdi.image", "fa.image", "fa5s.image", "fa.picture-o"):
            _draw_image(painter, color)
        elif name in ("mdi.movie", "mdi.movie-open-play", "fa.film", "fa5s.film", "fa.play-circle", "fa5s.play-circle"):
            _draw_movie(painter, color)
        elif name in ("mdi.view-carousel", "fa.clone", "fa5s.clone", "fa.images", "fa5s.images"):
            _draw_carousel(painter, color)
        else:
            painter.setPen(Qt.NoPen)
            painter.setBrush(QBrush(color))
            painter.drawEllipse(QRectF(9, 9, 6, 6))
    finally:
        painter.end()

    return QIcon(pixmap)


class _QtaCompat:
    """
    Wrapper compatible con la interfaz qtawesome.icon(...).

    Orden:
    1. Prueba el icono original solicitado.
    2. Prueba alias alternativos de QtAwesome/FontAwesome.
    3. Si todo falla, dibuja un icono local básico.
    """

    @staticmethod
    def icon(name, **kwargs):
        names_to_try = _QTA_ALIASES.get(name, [name])

        if _qta_real is not None:
            for icon_name in names_to_try:
                try:
                    real_icon = _qta_real.icon(icon_name, **kwargs)
                    if real_icon is not None and not real_icon.isNull():
                        return real_icon
                except Exception:
                    continue

        return _fallback_icon(name, **kwargs)


qta = _QtaCompat()