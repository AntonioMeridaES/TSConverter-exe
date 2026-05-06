#!/bin/bash
# ============================================
# EKConverter v2.0.1 - Build Script for Linux
# ============================================
# Requisitos previos:
#   sudo apt install python3 python3-pip python3-venv ffmpeg
#   pip3 install PyQt5 pyinstaller
# ============================================

set -e

echo "=== EKConverter v2.0.1 - Linux Build ==="
echo ""

# Instalar dependencias
echo "[1/3] Instalando dependencias..."
pip3 install PyQt5 pyinstaller

# Construir ejecutable
echo "[2/3] Construyendo ejecutable..."
python3 -m PyInstaller \
    --onefile \
    --windowed \
    --name "EKConverter" \
    --clean \
    main.py

echo "[3/3] ¡Build completado!"
echo ""
echo "Ejecutable generado en: dist/EKConverter"
echo "Para ejecutar: ./dist/EKConverter"
echo ""
echo "NOTA: Asegúrate de tener FFmpeg instalado en el sistema:"
echo "  sudo apt install ffmpeg"
