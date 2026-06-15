# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [v2.0.1] - 2026-05-22

### Added
- **Comprobación Automática de Actualizaciones**: Al iniciar la aplicación, un hilo en segundo plano (`UpdateCheckerThread`) consulta la página oficial de descargas para detectar nuevas versiones. Si existe una versión superior para la plataforma actual (Win/Mac), se emite una señal con la URL de descarga directa. No bloquea la interfaz ni ralentiza el arranque.
- **Iconografía Vectorial con QtAwesome (Material Design Icons)**: Se ha migrado toda la interfaz de iconos emoji Unicode a iconos vectoriales escalables proporcionados por la librería [`qtawesome`](https://github.com/spyder-ide/qtawesome). Los iconos proceden de la colección [Material Design Icons (MDI)](https://pictogrammers.com/library/mdi/) y se renderizan como fuentes vectoriales con color y tamaño controlados mediante `qta.icon('mdi.<nombre>', color='#hex')`. Iconos utilizados:
  - `mdi.home` — Botón de inicio
  - `mdi.movie-open-play` — Transformar vídeo
  - `mdi.view-carousel` — Crear carrusel
  - `mdi.plus` / `mdi.minus` — Steppers de duración y añadir elementos
  - `mdi.delete` — Quitar selección
  - `mdi.chevron-up` / `mdi.chevron-down` — Reordenar elementos
  - `mdi.folder-search` — Buscar archivo
  - `mdi.folder-open` — Abrir ruta del archivo
  - `mdi.play` — Reproducir resultado
  - `mdi.close` — Cancelar proceso
  - `mdi.image` / `mdi.movie` — Iconos de items en listas (imágenes y vídeos)
- **Test de actualización de versiones** (`test_update_checker.py`): Nuevas pruebas unitarias que validan la lógica de comparación de versiones y la detección de actualizaciones simulando respuestas HTML.

### Changed
- Los textos de los `QListWidgetItem` en las listas de archivos ahora contienen solo el nombre base del archivo (ej. `video.mp4`), sin prefijos emoji. La iconografía visual se gestiona exclusivamente mediante `item.setIcon(qta.icon(...))`, lo que separa la presentación visual del texto y facilita las pruebas automatizadas.
- Dependencia `qtawesome` añadida a `requirements.txt`.

### Fixed
- **Test `test_carousel_view_audio_drag_drop`**: Corregidas las aserciones que esperaban prefijos emoji en el texto de los items (ej. `🖼️  img1.png`) cuando la implementación real usa iconos Qt vectoriales y texto plano (`img1.png`).
- **Comprobación de Actualizaciones en macOS**: Resuelto un problema crítico donde la aplicación fallaba silenciosamente al comprobar nuevas versiones en macOS debido a la falta de certificados SSL predeterminados en Python (`CERTIFICATE_VERIFY_FAILED`). Se ha implementado un contexto SSL no verificado para la descarga del HTML de comprobación.

---

## [v2.0.1] - 2026-05-20

### Added
- **Soporte Drag & Drop Inteligente**: Permite arrastrar y soltar múltiples vídeos o imágenes directamente a la parrilla de conversión, así como archivos de audio en la sección de carruseles.
- **Cálculo y Visualización de la Duración de Medios**: Extrae automáticamente la duración real de archivos de audio y vídeo mediante FFmpeg y la muestra directamente en pantalla (ej. `video.mp4 (02:15)`) para un control preciso de la línea de tiempo.
- **Conversión Mixta a .TS**: Transforma múltiples archivos de vídeo y secuencias de imágenes en un único flujo de transporte (.ts).
- **Generador de Carruseles**: Crea carruseles de imágenes con audio de fondo integrados en un archivo .ts.
- **Estándar DVB‑T Estricto**: Salida garantizada a 1080p, H.264 (AVC), 30fps y CBR (Constant Bitrate) para máxima compatibilidad con hardware de modulación.
- **Consola de Registro Pulida**: Con un fondo claro violeta suave integrado, destaca con color, negrita y fuente de 14px las confirmaciones finales de éxito y error.
- **Advertencia de Sobrescritura Nativa de Windows**: Al presionar el botón de generación, si el archivo de salida ya existe físicamente en el disco, se lanzará una ventana clásica y nativa de alerta del sistema preguntando si se desea reemplazar.
- **Acceso Directo Post‑Procesamiento**: Al finalizar con éxito, se activan y muestran los botones de Abrir Ruta del Archivo y Reproducir.
- **Interfaz Moderna**: UI intuitiva desarrollada en PyQt5 con soporte nativo para pantallas de alta resolución.
- **Procesamiento Robusto**: Motor basado en FFmpeg para una conversión rápida y fiable.
- **Pruebas Unitarias Robustas**: Suite completa de pruebas con `pytest` y `pytest-qt` para validación de interfaz de usuario, procesado de FFmpeg y sistema de comprobación de versiones simulado.
