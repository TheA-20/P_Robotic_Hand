
# Proyecto Mano Robótica

Este repositorio contiene el código y módulos para el control y detección de movimientos en una mano robótica, utilizando visión por computadora y controladores electrónicos.

## Descripción
El proyecto permite detectar los dedos extendidos de una mano humana mediante una cámara y controlar una mano robótica en consecuencia. Utiliza OpenCV y MediaPipe para el procesamiento de imágenes y detección de manos, y módulos personalizados para la comunicación con hardware (servos, LCD, comunicación serial, etc.).

## Archivos y carpetas necesarios
- **Detector de dedos.py**: Script principal para la detección de dedos usando la cámara y el módulo HandTrackingModule.
- **HandTrackingModule.py**: Módulo para la detección y seguimiento de manos usando MediaPipe.
- **lcd_api.py** y **pico_i2c_lcd.py**: Módulos para el manejo de pantallas LCD vía I2C (necesarios si se utiliza hardware con display).
- **PROEYECTO_ MANOv2.py**: Interfaz gráfica y comunicación serial con la mano robótica (opcional, si se requiere GUI y control directo).
- **Pruebas/**: Scripts de prueba y ejemplos para el hardware y la integración de módulos (opcional, útil para desarrollo y pruebas).
- **fondo.png**: Imagen de fondo utilizada en la interfaz gráfica (si aplica).

## Dependencias principales
- Python 3.x
- OpenCV (`cv2`)
- MediaPipe (recomendado: versión 0.10.0 para compatibilidad)
- Tkinter (para la interfaz gráfica, si se usa PROEYECTO_ MANOv2.py)
- PySerial (para comunicación serial, si se usa hardware)
- MicroPython (para controladores tipo Pico, si se usa hardware)

## Instalación de dependencias
1. Instala las dependencias necesarias:
   ```bash
   pip install opencv-python mediapipe==0.10.0 pyserial
   ```
   Si usas la interfaz gráfica:
   ```bash
   pip install tk
   ```
   Si usas hardware con MicroPython, consulta la documentación de tu placa para instalar los módulos correspondientes.

2. Si tienes problemas con NumPy, asegúrate de usar una versión menor a 2.0.0:
   ```bash
   pip install numpy<2
   ```

## Ejecución
- Para detección de dedos:
   ```bash
   python "Detector de dedos.py"
   ```
- Para la interfaz gráfica y control de la mano robótica:
   ```bash
   python "PROEYECTO_ MANOv2.py"
   ```

## Hardware necesario y conexiones

Para la reproducción completa del proyecto, se requiere el siguiente hardware:

- **Microcontrolador**: Se recomienda una Raspberry Pi Pico, ESP32, Arduino u otro microcontrolador compatible con MicroPython o Python.
- **Servomotores**: 5 servos (uno por dedo) conectados a los pines GPIO del microcontrolador.
- **Cámara web**: Para la detección de la mano en tiempo real (conectada al PC donde se ejecuta el script de visión).
- **Pantalla LCD I2C** (opcional): Para mostrar información o estados del sistema. Se conecta a los pines I2C del microcontrolador.
- **Fuente de alimentación**: Asegúrate de alimentar los servos y el microcontrolador con una fuente adecuada (los servos pueden requerir alimentación externa).
- **Cables y protoboard**: Para realizar las conexiones entre los componentes.

### Conexiones básicas sugeridas
- Los pines de señal de los servos se conectan a los pines PWM del microcontrolador.
- El bus I2C (SDA, SCL) de la pantalla LCD se conecta a los pines I2C del microcontrolador.
- El microcontrolador puede comunicarse con la PC vía USB o comunicación serial para recibir los comandos de movimiento detectados por el script de visión.

### Flujo de funcionamiento
1. El script de Python en la PC detecta la posición de los dedos usando la cámara.
2. Los comandos de movimiento se envían al microcontrolador (por ejemplo, vía serial).
3. El microcontrolador mueve los servos de la mano robótica según los comandos recibidos.
4. (Opcional) El LCD muestra información relevante (estado, número de dedos detectados, etc.).

> **Nota:** Consulta los diagramas de conexión y la documentación de tu microcontrolador para detalles específicos de pines y configuración.

## Notas
- Sube únicamente los archivos mencionados arriba y omite carpetas como `__pycache__` o archivos de prueba innecesarios.
- Si tu proyecto utiliza imágenes, asegúrate de incluirlas (por ejemplo, `fondo.png`).
- Si usas hardware adicional, documenta los requisitos en una sección aparte o en un archivo adicional.

---

Este proyecto es parte de una práctica de visión por computadora y control de hardware con Python.
