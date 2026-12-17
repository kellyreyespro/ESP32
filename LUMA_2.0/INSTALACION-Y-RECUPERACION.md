# Instalación y recuperación

La placa de esta entrega se identificó como ESP32-D0WD-V3 rev. 3.1, MAC 48:e7:29:9f:6a:58, puerto COM7, flash 4 MB. El instalador comprueba la MAC y todos los hashes antes de escribir.

## Reinstalar el paquete entregado

Conecta USB al conector de la ESP32 entre EN y BOOT. Instala Python 3 y ejecuta desde esta carpeta:

```powershell
python -m pip install esptool pyserial
python .\instalar-o-recuperar.py --port COM7
```

La reinstalación del sistema de archivos restablece los recursos iniciales entregados. Exporta antes la configuración actual desde Diagnóstico si quieres conservar cambios posteriores. Los archivos deben mantenerse juntos; no utilices las particiones originales con la imagen LittleFS nueva.

## Recuperar exactamente la instalación anterior

```powershell
python .\instalar-o-recuperar.py --port COM7 --restore-original
```

Esto escribe el respaldo completo original en 0x0 y revierte aplicación, particiones y archivos. Recuperará también el nombre y los ajustes anteriores de Wi-Fi. El respaldo original tiene SHA-256 `5cec01f6ba1f4cb54159c32e1ca2163f444ddbb723eaed8ec23251ccf89d0646`.

Si no entra automáticamente al cargador, mantén BOOT, pulsa y suelta EN, inicia el comando y suelta BOOT cuando conecte. Si cambia el puerto, usa el que muestre el Administrador de dispositivos.

## Compilar el código fuente

Usa PlatformIO Core y Node/npm instalados desde sus fuentes oficiales. Dentro de `codigo-fuente/firmware/`:

```powershell
python -m pip install platformio
python -m platformio run -e luma2 -j 1
```

El archivo `platformio_override.ini` fija los pines, opciones y particiones. Se incluye una optimización de memoria del compilador para Windows. En Windows conviene copiar el proyecto y el directorio de PlatformIO a rutas cortas para evitar el límite de longitud de rutas. La compilación inicial descarga dependencias; el dispositivo terminado no necesita internet.

LittleFS usa explícitamente **formato de disco 2.0**; no generar una imagen 2.1 con este core. El generador usa bloques de 4096, lecturas/programación de 128, caché de 512, 352 bloques, offset 0x290000. Las particiones de aplicación son de 0x140000 cada una. El manifiesto de `compilado/` indica los offsets reales.

Las escrituras persistentes de recursos utilizan archivo temporal, validación y copia anterior. No se escribe cada fotograma ni cada movimiento del brillo. Una exportación de Diagnóstico restaura los recursos de forma individual con validación y revisiones; no equivale a restaurar el firmware completo.
