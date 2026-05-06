# EKConverter v2.0.1 🚀

**EKConverter** es una herramienta profesional de escritorio diseñada para la conversión de medios y generación de secuencias de transporte (.ts) compatibles con moduladores digitales, específicamente optimizada para el modelo **MD HD EASY**.

## ✨ Características Principales

*   **Conversión Mixta a .TS**: Transforma múltiples archivos de vídeo y secuencias de imágenes en un único flujo de transporte (.ts).
*   **Generador de Carruseles**: Crea carruseles de imágenes con audio de fondo integrados en un archivo .ts.
*   **Estándar DVB-T Estricto**: Salida garantizada a 1080p, H.264 (AVC), 30fps y CBR (Constant Bitrate) para máxima compatibilidad con hardware de modulación.
*   **Interfaz Moderna**: UI intuitiva desarrollada en PyQt5 con soporte nativo para pantallas de alta resolución (HiDPI/4K).
*   **Procesamiento Robusto**: Motor basado en FFmpeg para una conversión rápida y fiable.

## 🛠️ Especificaciones Técnicas de Salida

La aplicación está configurada para cumplir con los siguientes estándares de emisión:
- **Resolución**: 1920x1080 (Full HD)
- **Códec de Vídeo**: H.264 / AVC (Main Profile)
- **Tasa de Bits (Vídeo)**: 8 Mbps (CBR)
- **Audio**: AAC-LC 256kbps
- **Formato**: MPEG-TS (DVB-compliant)

## 🚀 Instalación y Desarrollo

### Requisitos previos
- Python 3.12+
- FFmpeg instalado y configurado en el PATH del sistema (necesario para el procesamiento de vídeo).

### Guía rápida para nuevos equipos
Si descargas este proyecto en un PC nuevo, sigue estos pasos:
1. Instala **Python**.
2. Instala **FFmpeg** y asegúrate de que puedes escribir `ffmpeg` en la terminal.
3. Instala las librerías del proyecto: `pip install -r requirements.txt`.
4. Ya puedes ejecutar la app con `python main.py`.

### Configuración del entorno
```powershell
# Instalar dependencias
pip install -r requirements.txt
```

### Ejecución
```powershell
python main.py
```

## 📦 Compilación de Ejecutables

El proyecto incluye scripts y configuraciones para generar ejecutables independientes:

*   **Windows**: 
    ```powershell
    python -m PyInstaller --onefile --windowed --name "EKConverter" --icon="icon.ico" --add-data "icon.png;." --clean main.py
    ```
*   **Linux/macOS**: Se incluyen scripts `.sh` para compilación nativa mediante PyInstaller.

---
© 2026 EKConverter - Uso Profesional / Empresa
