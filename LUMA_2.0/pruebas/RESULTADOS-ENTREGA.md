# Comprobación de entrega

16 de diciembre de 2026. Historial excluido por petición del usuario.

Verificado en la ESP32: instalación y hashes, Wi-Fi LUMA abierta, dos HTML y modelo original servidos desde LittleFS, 150 LED y GPIO23, límite 1000 mA y brillo 5 %, rojo/verde/azul por API, apagado/encendido, escena creada por usuario disponible al programador, efectos paralelos, permisos administrativos, preservación de escenas ajenas, dos clientes WebSocket sincronizados, configuración de arranque persistente después de reinicio por USB y reproducción sin solicitudes del navegador.

El usuario confirmó que la luz viajera recorre la tira y regresa. Los QR actuales fueron decodificados por software: Control configura la red abierta LUMA y Studio conserva la URL /programador. Las redirecciones del portal y su DNS se comprobaron en la ESP32; ver portal-cautivo-QR-WiFi.json. Las pruebas DOM de ambos editores y de combinación de versiones pasaron. Se conservan por transparencia registros de intentos anteriores y fallos corregidos; la ronda final de funciones está en funciones-entrega-final.log.

No se da por verificada una desconexión física de alimentación, lectura de QR desde una cámara de teléfono, calibración real de las 43 láminas, todos los gestos del editor en un teléfono ni una prueba prolongada de estabilidad. La comparación ampliada de 240 vectores no se completó; no se declara aprobada. La tira aún no está montada en las láminas.
