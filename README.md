# EKConverter v2.0.1 🚀

**EKConverter** es una herramienta profesional de escritorio diseñada para la conversión de medios y generación de secuencias de transporte (.ts) compatibles con moduladores digitales, específicamente optimizada para el modelo **MD HD EASY**.

## ✨ Características Principales

*   **Soporte Drag & Drop Inteligente**: Permite arrastrar y soltar múltiples vídeos o imágenes directamente a la parrilla de conversión, así como archivos de audio en la sección de carruseles.
*   **Cálculo y Visualización de la Duración de Medios**: Extrae automáticamente la duración real de archivos de audio y vídeo mediante FFmpeg y la muestra directamente en pantalla (ej. `video.mp4 (02:15)`) para un control preciso de la línea de tiempo.
*   **Conversión Mixta a .TS**: Transforma múltiples archivos de vídeo y secuencias de imágenes en un único flujo de transporte (.ts).
*   **Generador de Carruseles**: Crea carruseles de imágenes con audio de fondo integrados en un archivo .ts.
*   **Estándar DVB-T Estricto**: Salida garantizada a 1080p, H.264 (AVC), 30fps y CBR (Constant Bitrate) para máxima compatibilidad con hardware de modulación.
*   **Consola de Registro Pulida**: Con un fondo claro violeta suave integrado, destaca con **color, negrita y fuente de 14px** las confirmaciones finales de `ÉXITO` y de `ERROR`.
*   **Advertencia de Sobrescritura Nativa de Windows**: Al presionar el botón de generación, si el archivo de salida ya existe físicamente en el disco, se lanzará una ventana clásica y nativa de alerta del sistema de Windows (`MessageBoxW`) preguntando si se desea reemplazar.
*   **Acceso Directo Post-Procesamiento**: Al finalizar con éxito, se activan y muestran los botones de `📁 Abrir Ruta del Archivo` y `▶️ Reproducir` unificados con los colores primarios del tema.
*   **Interfaz Moderna**: UI intuitiva desarrollada en PyQt5 con soporte nativo para pantallas de alta resolución (HiDPI/4K), botones circulares (`+` y `−`) perfectamente centrados mediante alineación por layouts.
*   **Iconografía Vectorial con QtAwesome**: En las versiones modernas, los iconos de la interfaz utilizan la librería [`qtawesome`](https://github.com/spyder-ide/qtawesome), que proporciona acceso a la colección [Material Design Icons (MDI)](https://pictogrammers.com/library/mdi/) como fuentes vectoriales escalables. En la versión Legacy para Windows 7 pueden mostrarse iconos de compatibilidad ligeramente diferentes, priorizando la estabilidad en sistemas antiguos.
*   **Comprobación Automática de Actualizaciones**: Al iniciar la aplicación, se consulta en segundo plano (sin bloquear la interfaz) la página oficial de descargas para detectar si existe una versión más reciente. Si se encuentra una actualización, se muestra una notificación no intrusiva con un enlace directo de descarga. (Incluye soporte robusto para conexiones HTTPS sin certificados preinstalados en macOS).
*   **Procesamiento Robusto**: Motor basado en FFmpeg para una conversión rápida y fiable.

## 🛠️ Especificaciones Técnicas de Salida

La aplicación está configurada para cumplir con los siguientes estándares de emisión:
- **Resolución**: 1920x1080 (Full HD)
- **Códec de Vídeo**: H.264 / AVC (Main Profile)
- **Tasa de Bits (Vídeo)**: 8 Mbps (CBR)
- **Audio**: AAC-LC 256kbps
- **Formato**: MPEG-TS (DVB-compliant)

## 💻 Compatibilidad de Sistema y Requisitos para Windows Legacy

EKConverter se distribuye en varias versiones para cubrir distintos entornos de trabajo:

- **Windows moderno**: recomendado para Windows 10 y Windows 11.
- **Windows Legacy**: versión específica para equipos antiguos, orientada a **Windows 7 SP1 x64 o superior**.
- **macOS**: versión empaquetada como aplicación `.app` comprimida en `.zip`.

### Requisitos mínimos para Windows 7 Legacy

Para ejecutar correctamente la versión `EKConverter_Legacy_Win7`, el sistema debe cumplir estos requisitos:

- **Windows 7 Service Pack 1 x64** o superior.
- Sistema operativo de **64 bits**.
- **Microsoft Visual C++ Redistributable compatible con Windows 7**, preferiblemente versión 2015-2019 x64 / 14.29.x.
- **KB2999226** instalada: Universal C Runtime para Windows 7.
- **KB2670838** recomendada: Platform Update for Windows 7.
- Reinicio del sistema después de instalar los componentes anteriores.

> La versión Legacy no está pensada para Windows 7 RTM sin Service Pack 1. En sistemas Windows 7 recién instalados desde una imagen base, pueden faltar actualizaciones críticas, certificados raíz o runtimes necesarios para cargar correctamente PyQt5/Qt.

### Nota sobre Visual C++ Redistributable

No deben utilizarse instaladores recientes de Visual C++ Redistributable 2015-2022 que ya solo soportan Windows 10 o superior, como algunas versiones 14.5x. Para Windows 7 debe usarse una versión compatible con este sistema, por ejemplo la rama 14.29.x.

### Nota sobre iconografía en Windows Legacy

En la versión Legacy para Windows 7, algunos iconos pueden mostrarse con una apariencia ligeramente diferente respecto a la versión moderna. Esta diferencia es intencionada y responde a criterios de estabilidad: Windows 7 es un entorno antiguo y con limitaciones en la carga de ciertas fuentes o recursos gráficos modernos.

Esta diferencia es únicamente visual. No afecta a las funciones principales de la aplicación, al motor de conversión, a FFmpeg ni al comportamiento de los botones. La versión moderna mantiene la iconografía vectorial completa mediante QtAwesome, mientras que la versión Legacy prioriza la compatibilidad y estabilidad en Windows 7 SP1.

### Resolución mínima recomendada

La interfaz actual está diseñada para escritorio y funciona correctamente en resoluciones habituales:

- **1024 x 768**: resolución mínima trabajable.
- **1280 x 720 / 1280 x 800**: uso recomendado.
- **1366 x 768 o superior**: experiencia cómoda.
- **1920 x 1080**: experiencia óptima.

En resoluciones inferiores, como **800 x 600**, la aplicación puede resultar incómoda porque algunos paneles, listas o zonas de registro necesitan más espacio vertical.


## 🚀 Instalación y Desarrollo

### Requisitos previos
- Python 3.12+ para desarrollo y ejecución local moderna.
- FFmpeg instalado y configurado en el PATH del sistema durante el desarrollo.
- Para la versión ejecutable distribuida, FFmpeg se empaqueta junto con la aplicación.
- Para Windows 7, usar la versión **Legacy** y cumplir los requisitos indicados en el apartado de compatibilidad.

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

### Nota sobre herramientas Node.js (npx / npm)
Este es un proyecto **exclusivamente de Python**. No utiliza Node.js, JavaScript ni dependencias de npm. La ejecución de comandos como `npx eslint` o `npx npm audit` **fallará** devolviendo errores de archivos faltantes (ej. *ENOLOCK* o falta de *eslint.config.js*). Todas las dependencias se gestionan con `pip` y los análisis de código deben realizarse con herramientas de Python (como `flake8`, `pylint` o `pytest`).

## 📦 Compilación de Ejecutables

El proyecto está configurado para compilarse usando PyInstaller a través de su archivo de especificación (`EKConverter.spec`), el cual gestiona automáticamente las dependencias (como FFmpeg), los iconos y la configuración de ventana sin consola:

*   **Windows**:
    ```powershell
    # Compilar con el nombre por defecto (EKConverter_v2.0.1)
    python -m PyInstaller --clean EKConverter.spec
    
    # O especificando un nombre personalizado si se desea
    $env:EXE_NAME="EKConverter_v2.0.1"; python -m PyInstaller --clean EKConverter.spec
    ```
*   **macOS / Linux**:
    ```bash
    # Compilar usando el script nativo
    ./build_macos.sh
    
    # O directamente con PyInstaller
    python3 -m PyInstaller --clean EKConverter.spec
    ```

## 🧪 Pruebas Unitarias

El proyecto cuenta con una suite completa de pruebas automatizadas construida sobre `pytest` y `pytest-qt`. La suite valida los componentes críticos de la aplicación sin interferir con el entorno del usuario:

*   **Procesamiento Multimedia (`test_ffmpeg_processor.py`)**: Verifica comandos de conversión, generación de concatenaciones, validación de extensiones y archivos inexistentes.
*   **Interfaz de Usuario (`test_ui.py`)**: Asegura la correcta instanciación de ventanas, validación del Drag & Drop, listados dinámicos y dependencias. Se hacen simulaciones ("mocks") de las peticiones de red iniciales para que la ejecución sea ultrarrápida (menos de 1 segundo) y evitar cuelgues.
*   **Sistema de Versiones (`test_update_checker.py`)**: Comprueba la lógica de verificación de versiones mayores/menores simulando respuestas HTML de descarga.

Para ejecutar toda la suite de pruebas de una sola vez:

```powershell
python -m pytest -v
```

> **Nota para usuarios de Windows:** Es posible que al finalizar con éxito (ej. `15 passed in 0.60s`), veas un mensaje de error del tipo `PermissionError: [WinError 5] Acceso denegado` apuntando a la carpeta `pytest-current`. Este es un [fallo conocido e inofensivo de pytest](https://github.com/pytest-dev/pytest/issues) en Windows al intentar limpiar sus propias carpetas temporales demasiado rápido. No afecta en absoluto al resultado de las pruebas.

## 🛡️ Análisis de Seguridad y Vulnerabilidades (CVSS v3.1)

**Puntuación CVSS v3.1 Global: 3.3 (Bajo / Low)**  
*(La puntuación global del sistema viene determinada por el escenario de mayor severidad individual, correspondiente a la Denegación de Servicio Local).*

El software ha sido evaluado bajo los estándares del **Common Vulnerability Scoring System (CVSS v3.1)** para mitigar riesgos en la ejecución de procesamiento multimedia y comandos del sistema:

1. **Inyección de Comandos (CWE-78)**:
   - **Score: 0.0 (None)**.
   - **Análisis**: El motor de conversión utiliza `subprocess.Popen` pasando los argumentos de FFmpeg en formato de lista (`list`) y **sin** habilitar `shell=True`. Esto previene de forma absoluta que caracteres especiales o rutas maliciosas puedan inyectar comandos del sistema.
   
2. **Denegación de Servicio Local (CWE-400 / CWE-770)**:
   - **Vector**: `CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:N/I:N/A:L`
   - **Score: 3.3 (Low)**.
   - **Análisis**: Carga de archivos extremadamente pesados o corruptos (como imágenes con resoluciones gigantescas o vídeos mal formados) que puedan consumir excesiva memoria RAM o espacio en disco.
   - **Mitigación**:
     - En `validate_file()` se limitan estrictamente los tamaños de archivo permitidos (máx. 100 MB para imágenes y máx. 30 GB para vídeos).
     - Se utiliza `QImageReader` para leer las dimensiones de las imágenes antes de alojar los píxeles en memoria, descartando preventivamente imágenes de más de 16384x16384 píxeles (mitigando bombas de descompresión).
     - Se reduce la prioridad del hilo de CPU de los subprocesos de FFmpeg a `BELOW_NORMAL_PRIORITY_CLASS` en Windows. Esto garantiza que el sistema operativo priorice la GUI y otros programas en uso, evitando bloqueos y congelamientos del sistema operativo incluso con un consumo del 100% de CPU por parte de la conversión.
     - El procesamiento pesado se realiza en un hilo de fondo (`QThread`) con control de detención (`stop()`).

3. **Salto de Directorio / Lectura Arbitraria (CWE-22)**:
   - **Score: 0.0 (None)**.
   - **Análisis**: Todas las entradas son sanitizadas y validadas mediante `MediaProcessor.validate_file()`, forzando rutas absolutas con `os.path.abspath()` y verificando su existencia y extensión permitida. Las cajas de texto de ruta en la interfaz están configuradas como solo lectura (`setReadOnly(True)`), obligando al uso del diálogo nativo del sistema `QFileDialog` para evitar entradas manuales maliciosas.

4. **Archivos Temporales Inseguros (CWE-377 / CWE-379)**:
   - **Vector**: `CVSS:3.1/AV:L/AC:H/PR:L/UI:R/S:U/C:N/I:N/A:L`
   - **Score: 2.0 (Low)**.
   - **Análisis**: Fuga o manipulación de datos en directorios temporales globales en sistemas multiusuario sin control de privilegios.
   - **Mitigación**:
     - Las rutas de ficheros de configuración concat ya no se crean en el directorio temporal global, sino de manera confinada dentro de carpetas de sesión con nombres únicos generados por `tempfile.mkdtemp()`.
     - Se emplean políticas de borrado recursivo estricto al finalizar o abortar el proceso.

---

## 🧭 Futuras Mejoras Previstas

### Interfaz adaptable y soporte para resoluciones pequeñas

Como mejora futura, se plantea optimizar la interfaz para trabajar mejor en ventanas pequeñas o pantallas de baja resolución. La mejora prevista consistiría en:

- Añadir **scroll interno** en las vistas principales.
- Permitir que la ventana pueda reducirse más sin ocultar contenido.
- Revisar tamaños mínimos de botones, listas, consola de registro y anillo de progreso.
- Mantener una experiencia cómoda en resoluciones cercanas a **800 x 600**.
- Mejorar el comportamiento en tablets Windows o equipos con escalado de pantalla elevado.

Esta mejora no afecta al motor de conversión ni a FFmpeg; sería exclusivamente una evolución de interfaz de usuario.


## 🧠 Principios IPO (Interacción Persona-Ordenador)

La interfaz de EKConverter ha sido diseñada siguiendo los principios clásicos de la disciplina **IPO (Interacción Persona-Ordenador / Human-Computer Interaction)** para garantizar una experiencia de uso profesional, intuitiva y accesible:

### 1. 🎯 Visibilidad del Estado del Sistema
> *El usuario debe estar siempre informado de lo que ocurre en el sistema.*

- **Barra de progreso animada** (`ProgressRing`) visible durante toda la conversión.
- **Consola de registro en tiempo real** que emite eventos de cada paso del proceso (estandarización, concatenación, conversión, etc.).
- **Duración de medios visible** en la lista de archivos y en el input de audio, mostrando directamente cuánto dura cada elemento cargado.
- **Mensajes de éxito/error diferenciados** en negrita, color verde o rojo y 14px al finalizar el proceso.

### 2. 🔗 Correspondencia Sistema-Mundo Real
> *El lenguaje y los iconos deben corresponderse con el mundo del usuario.*

- Terminología familiar: "Convertir", "Reproducir", "Abrir Ruta del Archivo", "Carrusel", etc. en lugar de tecnicismos internos.
- **Iconos vectoriales Material Design** vía `qtawesome` en las versiones modernas (colección MDI): `mdi.movie-open-play` para vídeo, `mdi.image` para imágenes, `mdi.folder-search` para buscar archivo, `mdi.folder-open` para abrir carpeta, `mdi.play` para reproducir, `mdi.home` para inicio, etc. En Windows Legacy pueden mostrarse iconos de compatibilidad ligeramente simplificados, manteniendo siempre la identificación visual de cada acción.
- Confirmación de sobrescritura con la ventana nativa de Windows, igual que hacen el Explorador de Archivos y otras herramientas del SO.

### 3. 🛡️ Control y Libertad del Usuario
> *El usuario debe poder salir o deshacer acciones en cualquier momento.*

- **Botón "✖ Cancelar"** disponible durante toda la conversión para abortar el proceso de forma limpia y segura.
- **Confirmación de sobrescritura** antes de reemplazar cualquier archivo existente: el usuario decide, no el programa.
- **Botón "🏠 Inicio"** siempre visible en la barra de navegación para volver al menú principal.

### 4. 📐 Consistencia y Estándares
> *Los usuarios no deben tener que adivinar si distintas palabras o acciones significan lo mismo.*

- Paleta de colores unificada en toda la app: violeta primario `#463a86`, lilas suaves `#F0EDF5`, alertas en rojo `#c53030` y confirmaciones en verde `#2e7d32`.
- Botones `+` y `−` circulares con tamaño, estilo y comportamiento idénticos en ambas vistas (Conversión y Carrusel).
- Botones de acción post-proceso (`📁 Abrir Ruta` y `▶️ Reproducir`) con el mismo color primario en ambas secciones.

### 5. ⚠️ Prevención de Errores
> *Mejor prevenir que corregir: diseñar para que los errores no ocurran.*

- Campos de ruta en **modo solo lectura** (`setReadOnly(True)`): la ruta solo puede introducirse mediante el diálogo nativo del sistema, evitando rutas incorrectas.
- **Validación estricta** de tipo y tamaño de archivo antes de iniciar cualquier proceso (extensiones permitidas, tamaños máximos).
- Lista de archivos con **reordenamiento visual Drag & Drop interno** para que el usuario pueda corregir el orden antes de convertir.
- Diálogo de advertencia nativo ante sobrescritura de archivos existentes.

### 6. 🧩 Reconocimiento en vez de Recuerdo
> *El usuario no debe tener que memorizar información entre pantallas.*

- La **duración de cada medio** se muestra directamente junto al nombre del archivo en la lista, sin necesidad de consultar ninguna otra herramienta.
- El **nombre y la ruta del archivo de salida** se visualizan en un campo siempre visible antes de iniciar la operación.
- Los botones de resultado (`📁 Abrir Ruta` y `▶️ Reproducir`) aparecen automáticamente al finalizar, sin que el usuario tenga que recordar dónde guardó el archivo.

### 7. 🚀 Flexibilidad y Eficiencia de Uso
> *Los usuarios expertos deben poder realizar las mismas tareas con mayor rapidez.*

- **Drag & Drop** para añadir múltiples archivos de golpe desde el explorador de Windows, sin necesidad de abrir diálogos.
- **Reordenamiento por arrastre** directamente en la lista de vídeos.
- El proceso se lanza con un único clic tras cargar los archivos.

### 8. 🎨 Estética y Diseño Minimalista
> *No saturar la interfaz: mostrar solo la información relevante en cada momento.*

- Los botones de resultado (`📁 Abrir Ruta` y `▶️ Reproducir`) están **ocultos** hasta que la conversión finaliza con éxito. Solo aparecen cuando son relevantes.
- El botón de cancelar se deshabilita cuando no hay ningún proceso activo.
- La barra de progreso se oculta cuando el proceso no está en marcha.

### 9. 🛠️ Ayuda al Usuario para Reconocer, Diagnosticar y Corregir Errores
> *Los mensajes de error deben expresar claramente el problema y sugerir una solución.*

- Mensajes de error concretos en la consola: *"Error: Faltan archivos por seleccionar o ruta de salida."*, *"Conversión cancelada: el archivo de salida ya existe y se decidió no sobrescribir."*.
- **Código de colores** en la consola: rojo para errores, ámbar para avisos, verde para confirmaciones.
- Los errores de FFmpeg se transmiten en tiempo real al log para que el usuario pueda identificar el archivo problemático.

---

© 2026 EKConverter - Uso Profesional / Empresa

