# -*- coding: utf-8 -*-
"""
Runtime hook para mejorar la compatibilidad de la build Legacy con Windows 7.

Objetivo:
Evitar que PyInstaller/PyQt5 falle en Windows 7 cuando usa
os.add_dll_directory() para registrar carpetas de DLLs de Qt.

Importante:
No usamos ctypes aquí, porque en algunos Windows 7 virtualizados el módulo
_ctypes puede fallar al cargar con:
    DLL load failed while importing _ctypes: The parameter is incorrect.
"""

import os
import sys


class _NoopDllDirectoryHandle:
    """
    Objeto compatible con el handle que normalmente devuelve os.add_dll_directory().
    """

    def close(self):
        return None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


def _prepend_to_path(path):
    if not path:
        return

    dll_path = os.fsdecode(path)
    current_path = os.environ.get("PATH", "")
    path_parts = current_path.split(os.pathsep) if current_path else []

    if dll_path not in path_parts:
        os.environ["PATH"] = (
            dll_path + os.pathsep + current_path
            if current_path
            else dll_path
        )


# Asegurar que la carpeta temporal de PyInstaller sea importable.
if getattr(sys, "frozen", False):
    meipass = getattr(sys, "_MEIPASS", None)

    if meipass and meipass not in sys.path:
        sys.path.insert(0, meipass)

    exe_dir = os.path.dirname(sys.executable)
    if exe_dir and exe_dir not in sys.path:
        sys.path.insert(0, exe_dir)


# Parche seguro de os.add_dll_directory para Windows 7.
if sys.platform == "win32" and hasattr(os, "add_dll_directory"):
    _original_add_dll_directory = os.add_dll_directory

    def _legacy_safe_add_dll_directory(path):
        try:
            return _original_add_dll_directory(path)
        except OSError as exc:
            # WinError 127:
            # The specified procedure could not be found.
            #
            # En Windows 7 puede fallar AddDllDirectory. En ese caso,
            # añadimos la ruta al PATH del proceso y devolvemos un handle vacío.
            if getattr(exc, "winerror", None) != 127:
                raise

            _prepend_to_path(path)
            return _NoopDllDirectoryHandle()

    os.add_dll_directory = _legacy_safe_add_dll_directory