# Acceso con los QR actualizados

**LUMA-Control.png / SVG** contiene `WIFI:T:nopass;S:LUMA;;`: configura la conexión a la red abierta LUMA. Escanea, acepta Conectar y, si el teléfono lo muestra, toca Iniciar sesión en la red. La ESP32 tiene DNS y portal cautivo que dirigen a `http://4.3.2.1/usuario`.

El teléfono decide si abre automáticamente el portal. Un QR Wi-Fi no puede forzar esa apertura en todos los modelos. Si no aparece, abre `http://4.3.2.1/usuario` después de conectarte.

**LUMA-Studio.png / SVG** conserva `http://4.3.2.1/programador`. Úsalo después de conectarte a LUMA. No es posible distinguir Control y Studio utilizando dos QR con el mismo contenido Wi-Fi; ambos se unirían a la misma red y recibirían el mismo portal de Control.

Solo se modificaron los QR entregables y su generador. El QR de descarga que ya aloja Studio dentro de la placa sigue siendo un enlace directo a Control; se conserva su funcionamiento anterior. No se reescribió la flash ni se borraron las escenas guardadas.

Contenido verificado por un lector QR por software. Las respuestas DNS y las redirecciones del portal fueron comprobadas contra la ESP32; la apertura automática en un teléfono todavía requiere probarse en ese teléfono.
