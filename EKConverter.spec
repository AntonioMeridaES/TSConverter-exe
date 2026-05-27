# -*- mode: python ; coding: utf-8 -*-
# Build v2.1.0

import sys
import os

sys.path.insert(0, os.path.abspath('.'))

from PyInstaller.utils.hooks import collect_submodules, collect_data_files

block_cipher = None

# Detect platform
is_mac = sys.platform == 'darwin'
is_win = sys.platform == 'win32'

# App name can be overridden by environment variable (useful for CI)
app_name = os.getenv('EXE_NAME', 'EKConverter_v2.1.0')

# Base assets
datas = [('icon.png', '.')]

# Bundle qtawesome fonts and icon data files.
# Required for all builds: qtawesome uses dynamic resource loading
# (fonts, icon maps) that PyInstaller cannot auto-detect.
datas += collect_data_files('qtawesome')

# Add ffmpeg (detect name based on platform)
ffmpeg_file = 'ffmpeg.exe' if is_win else 'ffmpeg'
if os.path.exists(ffmpeg_file):
    datas.append((ffmpeg_file, '.'))

# Hidden imports — local packages (gui_views, app_core) are NOT installed
# via pip, so collect_submodules() silently returns [] for them in Python 3.8
# CI environments. We list every module explicitly to guarantee they are bundled.
# collect_submodules() is only used for qtawesome (a real installed package).
all_hidden = [
    # ── gui_views (all views and helpers) ──────────────────────────────────
    'gui_views',
    'gui_views.main_window',
    'gui_views.converter_view',
    'gui_views.carousel_view',
    'gui_views.drag_drop_list',
    'gui_views.progress_ring',
    # ── app_core (business logic) ───────────────────────────────────────────
    'app_core',
    'app_core.ffmpeg_processor',
    'app_core.update_checker',
] + collect_submodules('qtawesome')

a = Analysis(
    ['main.py'],
    pathex=[os.path.abspath('.')],
    binaries=[],
    datas=datas,
    hiddenimports=all_hidden,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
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
        icon='icon.png', # PyInstaller on Mac converts PNG/ICO to ICNS
        bundle_identifier='com.antoniomerida.ekconverter',
        info_plist={
            'NSHighResolutionCapable': 'True',
            'LSBackgroundOnly': 'False',
        },
    )
