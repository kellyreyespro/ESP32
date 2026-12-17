# Continuar LUMA 2.0 con Claude Code

Esta guía sirve para modificar o rehacer el proyecto con [Claude Code](https://claude.com/claude-code). Kelly Reyes y Saúl Barría trabajaron así: describían el cambio en español, Claude escribía el código, probaba en la ESP32 por USB y dejaba registros en `LUMA_2.0/pruebas/`.

## Antes de empezar

1. Clone el repositorio: `git clone https://github.com/kellyreyespro/ESP32.git`.
2. Instale Python 3 y luego `python -m pip install esptool pyserial littlefs-python`.
3. Para compilar el firmware, instale [PlatformIO](https://platformio.org/). El proyecto está en `LUMA_2.0/codigo-fuente/firmware/`, con el entorno `luma2` de `platformio_override.ini`.
4. Conecte la ESP32 por USB y anote el puerto COM.
5. Lea [GUIA_DE_USO.md](GUIA_DE_USO.md), [LUMA_2.0/API.md](LUMA_2.0/API.md) y [LUMA_2.0/VERSION_PUBLICA.md](LUMA_2.0/VERSION_PUBLICA.md).

## Dónde está cada cosa

| Quiero cambiar… | Archivo |
|---|---|
| La app de usuario (Control) | `LUMA_2.0/codigo-fuente/control-original.html`, los ajustes de `luma2.js` y `luma2.css`, y `assets-build.py`, que la empaqueta en `littlefs/www/usuario.html.gz` |
| La app de programador (Studio) | `LUMA_2.0/codigo-fuente/studio-original.html`, más los mismos `luma2.js`, `luma2.css` y `assets-build.py` |
| La API, las escenas o el motor de luz | `LUMA_2.0/codigo-fuente/firmware/wled00/luma2.cpp` y `luma_engine.h` |
| Las escenas, la tira o la interfaz iniciales | `LUMA_2.0/codigo-fuente/littlefs/data/*.json`, o `assets-build.py` si se crean desde cero |
| Los QR | `LUMA_2.0/codigo-fuente/make-qr.py` |
| La instalación en la placa | `LUMA_2.0/instalar-o-recuperar.py` y `LUMA_2.0/codigo-fuente/prepare-flash.py` |

## Instrucción para pegar en Claude Code

```text
Trabaja en el repositorio ESP32 (LUMA 2.0: WLED 16.0.1 + extensión LUMA en una ESP32-WROOM-32,
150 LED WS2812B en GPIO23 GRB, brillo máximo 5 %, red abierta LUMA en 4.3.2.1).
Lee README.md, GUIA_DE_USO.md, LUMA_2.0/API.md y LUMA_2.0/VERSION_PUBLICA.md antes de cambiar nada.
Cambio que necesito: <describe aquí el cambio>.
Reglas:
- Antes de escribir en la placa, exporta la configuración desde Diagnóstico y guarda un respaldo.
- No subas al repositorio ACCESO-ADMIN-PRIVADO.txt, admin.json, wsec.json, littlefs.bin ni volcados de flash.
- Mantén el límite de brillo del 5 % y el límite de corriente, salvo que yo pida otra cosa.
- Prueba en la ESP32 y deja el registro en LUMA_2.0/pruebas/. No des por probado lo que no se probó en la placa.
```

## Flujo para compilar e instalar

```powershell
cd LUMA_2.0\codigo-fuente
pio run -d firmware -e luma2        # compila el firmware
python .\prepare-flash.py           # copia los .bin a ..\compilado y actualiza el manifiesto
python .\assets-build.py            # regenera las apps y los datos; crea un PIN nuevo si no hay admin.json
python .\pack-fs.py                 # genera ..\compilado\littlefs.bin
cd ..
python .\instalar-o-recuperar.py --port COM7
```

`prepare-flash.py` busca `boot_app0.bin` en la carpeta de PlatformIO del usuario: revise esa ruta en su equipo. Antes de instalar en otra placa, lea las notas de [VERSION_PUBLICA.md](LUMA_2.0/VERSION_PUBLICA.md) sobre la MAC y los hashes.
