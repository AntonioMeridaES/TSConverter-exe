# -*- mode: python ; coding: utf-8 -*-
# Build v2.1.0

import sys
import os

sys.path.insert(0, os.path.abspath('.'))

from PyInstaller.utils.hooks import (
    collect_all,
    collect_submodules,
    collect_data_files,
)

block_cipher = None

# Detect platform
is_mac = sys.platform == 'darwin'
is_win = sys.platform == 'win32'

# App name can be overridden by environment variable (useful for CI)
app_name = os.getenv('EXE_NAME', 'EKConverter_v2.1.0')


def collect_local_package_as_data(package_dir):
    """
    Añade un paquete local como ficheros de datos usando tuplas (src, dest).

    Esto evita usar Tree(), que en algunas combinaciones de PyInstaller/plataforma
    puede provocar:
        ValueError: too many values to unpack (expected 2)

    Se usa como fallback para la build Legacy: si PyInstaller no mete algún módulo
    local dentro del PYZ, Python podrá importarlo desde sys._MEIPASS gracias al
    runtime hook.
    """
    collected = []

    if not os.path.isdir(package_dir):
        return collected

    for root, dirs, files in os.walk(package_dir):
        # Evitar cachés y basura de build
        dirs[:] = [
            d for d in dirs
            if d not in ('__pycache__', '.pytest_cache', '.mypy_cache')
        ]

        for filename in files:
            if not filename.endswith('.py'):
                continue

            src_path = os.path.join(root, filename)
            dest_dir = root.replace('\\', '/')

            collected.append((src_path, dest_dir))

    return collected


# Base collections
datas = [('icon.png', '.')]
binaries = []

# Include local source packages also as extracted data.
# Safety fallback for Legacy build.
datas += collect_local_package_as_data('gui_views')
datas += collect_local_package_as_data('app_core')

# Hidden imports
all_hidden = [
    # PyQt5 core modules
    'PyQt5',
    'PyQt5.QtCore',
    'PyQt5.QtGui',
    'PyQt5.QtWidgets',

    # gui_views package
    'gui_views',
    'gui_views.main_window',
    'gui_views.converter_view',
    'gui_views.carousel_view',
    'gui_views.drag_drop_list',
    'gui_views.icon_helper',
    'gui_views.progress_ring',

    # app_core package
    'app_core',
    'app_core.ffmpeg_processor',
    'app_core.update_checker',
]

# Add local modules automatically too.
try:
    all_hidden += collect_submodules('gui_views')
except Exception:
    pass

try:
    all_hidden += collect_submodules('app_core')
except Exception:
    pass

# Force PyQt5 collection.
try:
    pyqt5_datas, pyqt5_binaries, pyqt5_hiddenimports = collect_all('PyQt5')
    datas += pyqt5_datas
    binaries += pyqt5_binaries
    all_hidden += pyqt5_hiddenimports
except Exception:
    pass

# Bundle qtawesome only if installed.
# Modern build has qtawesome.
# Legacy build intentionally excludes qtawesome; icon_helper.py provides fallback QIcon().
try:
    datas += collect_data_files('qtawesome')
    all_hidden += collect_submodules('qtawesome')
except Exception:
    pass

# Add ffmpeg generated/copied by the workflow
ffmpeg_file = 'ffmpeg.exe' if is_win else 'ffmpeg'
if os.path.exists(ffmpeg_file):
    datas.append((ffmpeg_file, '.'))

# Runtime hooks
runtime_hooks_list = []
if is_win:
    runtime_hooks_list.append('pyinstaller_hooks/rth_win7_add_dll_directory.py')

a = Analysis(
    ['main.py'],
    pathex=[os.path.abspath('.')],
    binaries=binaries,
    datas=datas,
    hiddenimports=all_hidden,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=runtime_hooks_list,
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name=app_name,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='icon.ico' if is_win else 'icon.png',
)

# macOS specific Bundle configuration
if is_mac:
    app = BUNDLE(
        exe,
        name=f'{app_name}.app',
        icon='icon.png',
        bundle_identifier='com.antoniomerida.ekconverter',
        info_plist={
            'NSHighResolutionCapable': 'True',
            'LSBackgroundOnly': 'False',
        },
    )