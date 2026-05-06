#!/bin/bash
# ============================================
# EKConverter v2.0.1 - Build Script for macOS
# ============================================
# Requisitos previos:
#   brew install python ffmpeg
#   pip3 install PyQt5 pyinstaller
# ============================================

set -e

echo "=== EKConverter v2.0.1 - macOS Build ==="
echo ""

# Instalar dependencias
echo "[1/3] Instalando dependencias..."
pip3 install PyQt5 pyinstaller

# Construir app bundle
echo "[2/3] Construyendo aplicación..."
python3 -m PyInstaller \
    --onefile \
    --windowed \
    --name "EKConverter" \
    --clean \
    main.py

echo "[3/3] ¡Build completado!"
echo ""
echo "Aplicación generada en: dist/EKConverter"
echo "Para ejecutar: ./dist/EKConverter"
echo ""
echo "NOTA: Asegúrate de tener FFmpeg instalado:"
echo "  brew install ffmpeg"
