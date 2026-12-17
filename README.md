# ESP32 · LUMA 2.0: iluminación LED con ESP32

Una ESP32 controla la luz de la pieza **«Boris Moreno»**, de la Colección 01, una escultura de **43 láminas** con una tira de 150 LED. La placa crea su propia red Wi-Fi y desde ella sirve dos aplicaciones web: una **para el usuario**, que elige ambientes y colores, y otra **para el programador**, que diseña escenas, animaciones y efectos.

Proyecto de **Kelly Reyes** y **Saúl Barría** · Práctica profesional 2026 · División de Ingeniería (INI), Canal de Panamá.

| App de programador: LUMA Light Studio | App de usuario: LUMA Control |
|---|---|
| ![LUMA Light Studio](capturas/app_programador_studio.png) | ![LUMA Control](capturas/app_usuario_control.png) |

> Las capturas son de las apps reales de esta entrega. Se abrieron en una computadora con un servidor de demostración que responde como la ESP32, sin la placa conectada.

## Cómo se usa, en un minuto

1. Encienda la ESP32 y la tira con su fuente de 5 V, con la tierra compartida.
2. Conéctese a la red Wi-Fi **LUMA**, que es abierta y no tiene contraseña. También puede escanear el QR de Control. Si el teléfono avisa que la red no tiene internet, elija **permanecer conectado**.
3. Abra la app que necesite:

| App | Dirección | Para quién | QR |
|---|---|---|---|
| **LUMA Control** (usuario) | `http://4.3.2.1/usuario` | Cualquier persona frente a la pieza | [`QR/LUMA-Control.png`](LUMA_2.0/QR/LUMA-Control.png): conecta a la red LUMA |
| **LUMA Light Studio** (programador) | `http://4.3.2.1/programador` | Quien programa la instalación; para guardar cambios pide el PIN | [`QR/LUMA-Studio.png`](LUMA_2.0/QR/LUMA-Studio.png): abre Studio, después de conectarse |

La luz la ejecuta la ESP32, así que sigue encendida aunque se cierre el navegador. Al encender, la pieza arranca con la escena **Luz viajera**.

La guía completa, paso a paso, está en **[GUIA_DE_USO.md](GUIA_DE_USO.md)**: conexión, las dos apps, reinstalación y recuperación.

## Qué hay dentro

| Parte | Detalle |
|---|---|
| Placa | ESP32-WROOM-32 (ESP32-D0WD-V3), flash de 4 MB, conectada por USB (CP210x) |
| Luces | 150 LED WS2812B en GPIO23, orden GRB. Límite de corriente de WLED: 1000 mA. Brillo máximo: **5 %**, fijado en el servidor |
| Firmware | [WLED](https://github.com/wled/WLED) 16.0.1 con la extensión **LUMA 2.0**: API protegida, escenas compartidas, motor de efectos y sincronización por WebSocket |
| Red | Punto de acceso abierto **LUMA** en `4.3.2.1`, con DNS y portal cautivo. No se conecta a otras redes ni necesita internet |
| Archivos web | LittleFS: las dos apps, el modelo 3D original de la pieza, los logos y los QR |

## Contenido del repositorio

```text
ESP32/
├── README.md                 este archivo
├── GUIA_DE_USO.md            cómo se usa: conexión, app de usuario, app de programador, reinstalar y recuperar
├── REPLICAR_CON_CLAUDE.md    cómo continuar o modificar el proyecto con Claude Code
├── capturas/                 capturas de las apps y los dos QR
└── LUMA_2.0/                 paquete de la entrega del 16/12/2026
    ├── README.md                       resumen técnico original de la entrega
    ├── VERSION_PUBLICA.md              qué se retiró de este repositorio y cómo regenerarlo
    ├── API.md                          API REST y WebSocket de la ESP32
    ├── INSTALACION-Y-RECUPERACION.md   instalar, recuperar y compilar
    ├── instalar-o-recuperar.py         instalador por USB (esptool), comprueba la placa y los hashes
    ├── configuracion-inicial.json      configuración, escenas e interfaz de la entrega
    ├── QR/                             QR de Control y Studio (PNG y SVG)
    ├── interfaces/                     las dos apps (usuario.html y programador.html) y sus recursos
    ├── compilado/                      bootloader, particiones y firmware con sus hashes (sin littlefs.bin, ver VERSION_PUBLICA.md)
    ├── codigo-fuente/                  firmware WLED + LUMA, generadores de LittleFS y pruebas
    ├── backup-original/                respaldo de la instalación anterior: interfaces, configuración y particiones
    ├── backup-antes-correccion-destellos/  firmware y configuración antes de corregir los destellos
    └── pruebas/                        registros reales de instalación y de pruebas en la placa
```

## Seguridad: qué no se publica

El repositorio es público, así que **no** incluye:

- `ACCESO-ADMIN-PRIVADO.txt`, con el PIN de administración de Studio;
- `codigo-fuente/littlefs/data/admin.json`, con el hash del PIN, y `codigo-fuente/littlefs/wsec.json`, con la clave OTA;
- `compilado/littlefs.bin`, la imagen del sistema de archivos que contiene esos dos archivos;
- `backup-original/flash-original-completa.bin` y `backup-original/filesystem/wsec.json`, porque guardan las claves Wi-Fi de la instalación anterior.

Esos archivos los conserva el equipo en el paquete original. Para instalar desde cero con un PIN nuevo, siga [LUMA_2.0/VERSION_PUBLICA.md](LUMA_2.0/VERSION_PUBLICA.md). El PIN viaja por una red local abierta: use la instalación solo en el lugar previsto.

## Estado y pruebas

Se verificó **en la ESP32**, el 16/12/2026:

- instalación y hashes;
- red LUMA abierta;
- las dos apps y el modelo servidos desde LittleFS;
- 150 LED en GPIO23 y los límites de 1000 mA y 5 %;
- rojo, verde y azul por API, y apagado y encendido;
- escenas compartidas entre usuario y programador, y efectos paralelos;
- permisos de administrador;
- dos clientes sincronizados por WebSocket;
- arranque persistente tras reiniciar;
- corrección de los destellos al cambiar colores, que el usuario confirmó a simple vista.

Detalle en [`LUMA_2.0/pruebas/`](LUMA_2.0/pruebas/).

**Pendiente:**

- montar y calibrar la tira en las 43 láminas: el reparto actual de los LED es provisional y se edita desde Studio;
- probar los QR con la cámara de un teléfono;
- hacer una prueba prolongada de estabilidad.

## Créditos y licencias

- **LUMA 2.0** (apps, extensión del firmware, documentación): Kelly Reyes y Saúl Barría, con Claude Code. Práctica profesional INI 2026, Canal de Panamá.
- **WLED** © 2016-presente Christian Schwinne y colaboradores de WLED, bajo licencia [EUPL v1.2](LUMA_2.0/codigo-fuente/firmware/LICENSE) o posterior. El código de `codigo-fuente/firmware/` conserva esa licencia.
- Este proyecto también aparece en el catálogo de proyectos de la práctica: [iniedm2026-jpg.github.io/SAULKELLYJULIAN](https://iniedm2026-jpg.github.io/SAULKELLYJULIAN/).
