# -*- coding: utf-8 -*-
"""
Runtime hook para mejorar la compatibilidad de la build Legacy con Windows 7.

Corrige dos cosas:

1. En Windows 7, os.add_dll_directory() puede fallar con WinError 127 cuando
   PyInstaller/PyQt5 intentan registrar la carpeta de DLLs de Qt.

2. Añade sys._MEIPASS al sys.path para que los paquetes locales copiados como
   datos (gui_views y app_core) sean importables en runtime si PyInstaller 5
   no los incluye correctamente dentro del PYZ.
"""

import ctypes
from ctypes import wintypes
import os
import sys


# ─────────────────────────────────────────────
# 1) Ensure extracted PyInstaller folder is importable
# ─────────────────────────────────────────────
if getattr(sys, "frozen", False):
    meipass = getattr(sys, "_MEIPASS", None)

    if meipass and meipass not in sys.path:
        sys.path.insert(0, meipass)

    # Fallback extra: current executable directory
    exe_dir = os.path.dirname(sys.executable)
    if exe_dir and exe_dir not in sys.path:
        sys.path.insert(0, exe_dir)


# ─────────────────────────────────────────────
# 2) Windows 7-safe os.add_dll_directory fallback
# ─────────────────────────────────────────────
class _NoopDllDirectoryHandle:
    """
    Objeto compatible con el handle que normalmente devuelve os.add_dll_directory().
    PyInstaller/PyQt5 pueden llamar a close(), así que dejamos una implementación
    segura que no hace nada.
    """

    def close(self):
        return None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


if sys.platform == "win32" and hasattr(os, "add_dll_directory"):
    _original_add_dll_directory = os.add_dll_directory

    def _legacy_safe_add_dll_directory(path):
        try:
            return _original_add_dll_directory(path)
        except OSError as exc:
            # WinError 127:
            # The specified procedure could not be found.
            #
            # En Windows 7 suele aparecer cuando se intenta usar AddDllDirectory.
            if getattr(exc, "winerror", None) != 127:
                raise

            dll_path = os.fsdecode(path)

            # Fallback 1: SetDllDirectoryW
            try:
                ctypes.windll.kernel32.SetDllDirectoryW.argtypes = [wintypes.LPCWSTR]
                ctypes.windll.kernel32.SetDllDirectoryW.restype = wintypes.BOOL
                ctypes.windll.kernel32.SetDllDirectoryW(dll_path)
            except Exception:
                pass

            # Fallback 2: añadir la carpeta al PATH del proceso.
            current_path = os.environ.get("PATH", "")
            path_parts = current_path.split(os.pathsep) if current_path else []

            if dll_path not in path_parts:
                os.environ["PATH"] = (
                    dll_path + os.pathsep + current_path
                    if current_path
                    else dll_path
                )

            return _NoopDllDirectoryHandle()

    os.add_dll_directory = _legacy_safe_add_dll_directory