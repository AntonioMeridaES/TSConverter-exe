# -*- mode: python ; coding: utf-8 -*-
# Build v2.0.2 - Fixed macOS terminal and icon

import sys
import os

block_cipher = None

# Detect platform
is_mac = sys.platform == 'darwin'
is_win = sys.platform == 'win32'

# App name can be overridden by environment variable (useful for CI)
app_name = os.getenv('EXE_NAME', 'EKConverter_v2.0.1')

# Base assets
datas = [('icon.png', '.')]

# Add ffmpeg (detect name based on platform)
ffmpeg_file = 'ffmpeg.exe' if is_win else 'ffmpeg'
if os.path.exists(ffmpeg_file):
    datas.append((ffmpeg_file, '.'))

a = Analysis(
    ['main.py'],
    pathex=[os.path.abspath('.')],
    binaries=[],
    datas=datas,
    hiddenimports=[
        'gui_views', 'gui_views.main_window', 'gui_views.converter_view', 'gui_views.carousel_view', 
        'gui_views.drag_drop_list', 'gui_views.progress_ring',
        'app_core', 'app_core.ffmpeg_processor', 'app_core.update_checker'
    ],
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



