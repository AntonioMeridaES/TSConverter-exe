"""
icon_helper.py — Unified icon interface for all views.

- Modern build (Python 3.12): qtawesome is installed → real MDI vector icons.
- Legacy build  (Python 3.8):  qtawesome is NOT installed → empty QIcon() fallback.
  The app works correctly in both cases; buttons retain their text labels.
"""

try:
    import qtawesome as _qta_real

    class _QtaCompat:
        """Pass-through to real qtawesome."""
        @staticmethod
        def icon(name, **kwargs):
            return _qta_real.icon(name, **kwargs)

    qta = _QtaCompat()

except ImportError:
    from PyQt5.QtGui import QIcon

    class _QtaFallback:
        """No-op fallback — returns an empty QIcon when qtawesome is absent."""
        @staticmethod
        def icon(name, **kwargs):
            return QIcon()

    qta = _QtaFallback()
