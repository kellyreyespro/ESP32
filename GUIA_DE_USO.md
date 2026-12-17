# Guía de uso · LUMA 2.0 con ESP32

Esta guía es para quien enciende la pieza, para quien la usa y para quien la programa. Lo técnico está en [LUMA_2.0/API.md](LUMA_2.0/API.md) y [LUMA_2.0/INSTALACION-Y-RECUPERACION.md](LUMA_2.0/INSTALACION-Y-RECUPERACION.md).

## 1. Lo que necesita

- La ESP32 de la entrega: ESP32-WROOM-32 con flash de 4 MB y el firmware LUMA 2.0 ya cargado.
- La tira WS2812B de 150 LED conectada a **GPIO23**, con su fuente de **5 V** y la **tierra compartida** con la ESP32.
- Un teléfono, tableta o computadora con Wi-Fi.

> **No alimente la tira completa desde el USB de la computadora.** El USB solo sirve para programar la placa. Antes de encender, revise la polaridad, la alimentación, el pin de datos (DIN), la resistencia y el nivel lógico. El firmware no reemplaza esa comprobación física.

## 2. Encender y conectarse

1. Encienda la fuente de 5 V. En unos segundos la ESP32 crea la red Wi-Fi **LUMA**, que es abierta y no tiene contraseña.
2. Conéctese a **LUMA** de una de estas dos formas:
   - escanee el QR **[LUMA-Control](LUMA_2.0/QR/LUMA-Control.png)**, que configura la conexión a la red abierta, y acepte **Conectar**;
   - o elíjala en la lista de redes Wi-Fi.
3. Si el teléfono avisa que la red **no tiene internet**, elija **permanecer conectado**.
4. Muchos teléfonos abren solos el portal y llevan a la app de usuario. Si no se abre, escriba la dirección a mano:
   - usuario: **http://4.3.2.1/usuario**
   - programador: **http://4.3.2.1/programador**, o el QR **[LUMA-Studio](LUMA_2.0/QR/LUMA-Studio.png)** después de conectarse.

<img src="capturas/qr_control.png" width="160" alt="QR de Control"> <img src="capturas/qr_studio.png" width="160" alt="QR de Studio">

Las dos apps vienen dentro de la ESP32: no hay que instalar nada. La luz la ejecuta la placa, así que **sigue encendida aunque se cierre el navegador**. Varias personas pueden conectarse a la vez: lo que hace una se ve en las demás, porque las apps se sincronizan por WebSocket.

## 3. App de usuario: LUMA Control

`http://4.3.2.1/usuario` · pensada para el celular.

<img src="capturas/app_usuario_celular.png" width="320" alt="LUMA Control en un celular">

| Parte | Para qué sirve |
|---|---|
| Barra **LUMA 2.0** | Estado de la conexión, cantidad de LED y escena que está sonando. **Al encender** muestra o cambia la escena de arranque, si el programador lo permite. **Studio** abre la app de programador |
| **Control real** | Vista 3D de la pieza con la luz actual: se gira arrastrando y tiene **＋ / −** para acercar. El botón **⏻** enciende o apaga las luces |
| **Brillo** | Ajusta la intensidad hasta el **límite de la instalación (5 %)** |
| Pestaña **Ambientes** | Botones con las escenas que dejó el programador, por ejemplo **Luz viajera**. Un toque y la pieza cambia |
| Pestaña **Colores** | Un color fijo para toda la pieza, con tono y saturación; se aplica al instante |
| Pestaña **Mi diseño** | Crear una luz propia: <br>1. tocar o arrastrar sobre el modelo, o elegir las láminas por número (por ejemplo, de la 5 a la 10); <br>2. escoger el color, el efecto y la velocidad; <br>3. **＋ Agregar pincelada**. <br>Las pinceladas van **en orden** o **a la vez**. Hay **Repetir diseño**, **▶ Reproducir**, **■ Detener** y **Guardar como botón**: el diseño queda en **Mis ambientes** |

Si la app no encuentra la placa, muestra **Sin conexión**. Aun así se pueden probar los ambientes en la vista 3D, sin tocar las luces reales.

## 4. App de programador: LUMA Light Studio

`http://4.3.2.1/programador` · pensada para computadora o tableta.

![LUMA Light Studio](capturas/app_programador_studio.png)

### Barra LUMA 2.0, solo en Studio

| Botón | Qué hace |
|---|---|
| **Administrar** | Pide el **PIN** de administrador. Da un permiso de 8 horas para guardar cambios protegidos. Tras 5 intentos fallidos hay que esperar un minuto |
| **Al encender** | Escena, color, brillo y velocidad con que arranca la pieza cada vez que recibe corriente. **Probar** la ejecuta sin reiniciar |
| **Interfaz de usuario** | Elige qué ve el usuario en Control: botones, iconos, colores, categorías y favoritos, permisos para colores, diseños propios y arranque, y vista previa de teléfono |
| **Diagnóstico** | Estado de la ESP32: memoria, almacenamiento, clientes conectados y último error. También **exporta** y **restaura** los recursos (escenas, configuración e interfaz) |

### Pestañas del estudio

| Pestaña | Uso |
|---|---|
| **Luces** | «Ilumina tu pieza»: color fijo, con tono, saturación y los atajos Cálida, Neutra y Fría, o movimiento: subir y bajar, luz viajera, luz fija, ida y vuelta, respirar o arcoíris. También tiene el pincel de luz sobre el modelo 3D. **Controlar luces reales** pasa de la vista previa a la pieza física |
| **Animar** | Secuencias por pasos. En cada paso se elige qué se ilumina, el color, la intensidad, la duración y el recorrido por láminas. Se puede repetir, y al terminar la pieza mantiene la luz o se apaga. Trae ejemplos como Subir y bajar, Luz viajera, Arcoíris, Respirar y Atardecer |
| **Pintar** | Pincel LED por LED: un punto, un rango o una selección. Tiene degradados entre dos colores y zonas rápidas (Base, Centro, Cabeza, Todo) |
| **Efectos** | Efectos de WLED compatibles, mediante la API protegida |
| **Mis escenas** | Escenas guardadas en la ESP32, que se comparten con todos los dispositivos |
| **Configuración** | La tira: LED conectados, LED visibles y LED en el cajón, que quedan apagados. También la distribución de los LED por lámina |
| **Programador** | Creador visual de animaciones: línea de tiempo con los pasos, prueba del recorrido, repeticiones y acción al terminar |

### Cómo se guarda

- Las escenas, la configuración y la interfaz se guardan **en la ESP32**, no en el navegador. Cada recurso tiene un número de revisión.
- Si dos personas editan lo mismo a la vez, la app avisa del **conflicto** y pide elegir qué versión queda.
- Si se pierde la conexión, los cambios confirmados quedan **pendientes** y se sincronizan al volver.
- Las vistas previas no se guardan ni cambian el arranque.

### Límites que conviene saber

- Brillo máximo del **5 %**, controlado por el servidor. El limitador de corriente de WLED es una estimación, no una medición.
- Hasta 80 pasos por escena y 100 escenas, siempre que quepan en 32 KiB por recurso. Una petición no puede pasar de 24 KiB.
- Los fotogramas completos ocupan más espacio que las escenas por zonas.
- El reparto de los 150 LED entre las 43 láminas es **provisional**. Se calibra desde **Configuración** cuando la tira esté montada en la pieza.

## 5. Reinstalar o recuperar la placa

Conecte el cable USB al conector de la ESP32, el que está entre **EN** y **BOOT**. Necesita Python 3 con `esptool` y `pyserial`.

```powershell
python -m pip install esptool pyserial
python .\LUMA_2.0\instalar-o-recuperar.py --port COM7
```

- El instalador comprueba la **MAC de la placa** y el **hash** de cada archivo antes de escribir.
- Reinstalar el sistema de archivos devuelve las escenas y la interfaz a las de la entrega. Antes, exporte la configuración desde **Diagnóstico**.
- En este repositorio público falta `compilado/littlefs.bin`, porque lleva el PIN. Para generarlo con un PIN nuevo, siga **[LUMA_2.0/VERSION_PUBLICA.md](LUMA_2.0/VERSION_PUBLICA.md)**.
- Si la placa no entra sola al cargador: mantenga **BOOT**, pulse y suelte **EN**, inicie el comando y suelte **BOOT** cuando conecte. Si el puerto no es COM7, use el que muestre el Administrador de dispositivos.

## 6. Problemas frecuentes

| Problema | Qué hacer |
|---|---|
| No aparece la red LUMA | Revise la alimentación de 5 V y espere unos segundos. Si sigue sin aparecer, reinicie con **EN** |
| El teléfono se desconecta solo de LUMA | Cuando avise que la red no tiene internet, elija **permanecer conectado** |
| No se abre la app al conectarse | Escriba la dirección a mano: `http://4.3.2.1/usuario` o `http://4.3.2.1/programador` |
| Studio no deja guardar | Pulse **Administrar** e ingrese el PIN. Si falló 5 veces, espere un minuto |
| Las luces no cambian, pero la vista 3D sí | En Studio, active **Controlar luces reales** |
| Destellos al cambiar colores | Se corrigieron el 16/12/2026; ver [pruebas/CORRECCION-DESTELLOS.md](LUMA_2.0/pruebas/CORRECCION-DESTELLOS.md). Si vuelven, reinstale el firmware de `compilado/` |
| Volver a la instalación anterior | `instalar-o-recuperar.py --restore-original` con el respaldo completo, que el equipo conserva en privado porque tiene claves Wi-Fi |
