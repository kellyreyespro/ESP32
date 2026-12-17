# LUMA 2.0

Entrega para ESP32-WROOM-32, flash de 4 MB, 150 LED WS2812B, GPIO23, GRB.
El historial se excluyó por petición del usuario el 16 de diciembre de 2026.

## Uso inmediato

1. Alimenta la ESP32 y la tira desde su instalación de 5 V con tierra compartida.
2. Únete a la red **LUMA**, abierta y sin contraseña. Acepta permanecer conectado aunque no tenga internet.
3. Abre **http://4.3.2.1/usuario** o escanea **QR/LUMA-Control.png**.
4. Para programar: **http://4.3.2.1/programador**, botón **Administrar**. El PIN está en **ACCESO-ADMIN-PRIVADO.txt**.
   *(Versión pública: `ACCESO-ADMIN-PRIVADO.txt` y `compilado/littlefs.bin` no se publican; ver `VERSION_PUBLICA.md`.)*

La iluminación se ejecuta en la ESP32 y continúa al cerrar el navegador. El inicio original es Luz viajera. El QR de Control ahora configura la conexión Wi-Fi abierta LUMA. El QR de Studio conserva su URL y se usa después de conectarse. Consulta `QR/LEEME-ACCESO.md`. El portal cautivo depende del sistema operativo; las direcciones directas funcionan independientemente de su apertura automática.

## Funciones

- Interfaces Studio y Control originales conservadas, con su mismo modelo 3D y logos.
- Colores, pintura por LED y lámina, secuencias, efectos paralelos y fotogramas personalizados.
- Escenas compartidas guardadas en la ESP32; sincronización WebSocket y revisiones por recurso.
- Inicio automático configurable desde ambas interfaces.
- Personalización de botones, categorías, favoritos, permisos y vista previa de teléfono desde Studio.
- Cambios confirmados sin conexión pendientes de sincronización y resolución de conflictos.
- Diagnóstico y exportación/restauración de recursos compatibles.

## Límites de esta instalación

Se conservan 150 LED, GPIO23, WS281x, GRB y límite de corriente WLED de **1000 mA**. El brillo se limita en el servidor al **5 %** para esta entrega. El limitador de WLED es una estimación, no una medición eléctrica. No se debe alimentar la tira completa desde el USB de la computadora.

La tira todavía no está montada en las 43 láminas. El reparto actual distribuye los 150 LED visibles uniformemente; es provisional y editable desde Studio. Hay que calibrarlo al montar la maqueta. Este firmware no sustituye una comprobación física de polaridad, alimentación, DIN, resistencia ni nivel lógico.

La API admite peticiones de hasta **24 KiB**, recursos persistentes de hasta **32 KiB**, hasta 80 pasos por escena y 100 escenas si caben dentro de esos límites. Los fotogramas completos consumen más espacio que las escenas por zonas. Las peticiones excesivas se rechazan expresamente. La radio permite varios dispositivos; las pruebas de clientes y estabilidad ejecutadas se detallan en `pruebas/`.

Los archivos web comparten el modelo comprimido y se transmiten desde LittleFS sin cargar el HTML completo en RAM. Las URL `/data`, `/settings`, `/edit`, `/upload`, `/json/cfg` y las órdenes WebSocket antiguas no permiten saltarse la API protegida. Las actualizaciones de firmware de esta entrega se realizan por USB. El PIN viaja en una red local abierta: la instalación debe usarse en el entorno local previsto.

## Archivos

- `compilado/`: aplicación, particiones, bootloader, inicialización OTA y LittleFS con hashes.
- `codigo-fuente/firmware/`: WLED v16.0.1 y extensión LUMA; `wled00/luma2.cpp` contiene API y persistencia; `wled00/luma_engine.h`, el motor.
- `codigo-fuente/littlefs/`: archivos que aloja la placa.
- `interfaces/`: HTML actualizados, assets y manifiesto del modelo original.
- `backup-original/`: respaldo completo de 4 MB verificado contra la flash original, configuración y presets anteriores.
- `QR/`: exactamente dos destinos, Control y Studio, en PNG y SVG.
- `pruebas/`: resultados reales y pruebas DOM, identificadas por separado.

Consulta `INSTALACION-Y-RECUPERACION.md` y `API.md`. Conserva de forma privada el PIN y el respaldo original.
