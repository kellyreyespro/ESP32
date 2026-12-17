# Versión pública del paquete LUMA 2.0

Este paquete es la entrega del 16/12/2026, **sin los archivos que contienen secretos**, porque el repositorio es público. Todo lo demás está tal como se entregó.

## Archivos retirados

| Archivo | Por qué no se publica |
|---|---|
| `ACCESO-ADMIN-PRIVADO.txt` | Contiene el PIN de administrador de LUMA Light Studio |
| `codigo-fuente/littlefs/data/admin.json` | Hash del PIN con su sal. Con un PIN de 6 dígitos, el hash permite adivinarlo |
| `codigo-fuente/littlefs/wsec.json` | Clave OTA de WLED |
| `compilado/littlefs.bin` | Imagen del sistema de archivos que se graba en la placa: incluye los dos archivos anteriores |
| `backup-original/flash-original-completa.bin` | Copia exacta de la flash anterior, con las claves Wi-Fi de esa instalación |
| `backup-original/filesystem/wsec.json` | Claves Wi-Fi y OTA de la instalación anterior |

El equipo conserva los originales en el paquete privado `LUMA_2.0.zip`. Sin ellos, la placa entregada **sigue funcionando igual**: estos archivos solo hacen falta para reinstalarla o recuperarla.

`compilado/flash-manifest.json` y `compilado/littlefs-manifest.json` conservan los hashes de la entrega. El instalador los compara antes de escribir, así que **con un `littlefs.bin` nuevo hay que actualizar el manifiesto**, como se explica abajo.

## Instalar desde este repositorio con un PIN nuevo

Necesita Python 3 con `littlefs-python`, `esptool` y `pyserial`. Ejecute desde `LUMA_2.0/codigo-fuente/`:

```powershell
python -m pip install littlefs-python esptool pyserial
python .\assets-build.py     # crea littlefs/data/admin.json con un PIN nuevo, littlefs/wsec.json con otra clave OTA y ..\ACCESO-ADMIN-PRIVADO.txt
python .\pack-fs.py          # genera ..\compilado\littlefs.bin y littlefs-manifest.json
python -c "import json,hashlib,pathlib;d=pathlib.Path('../compilado');m=json.loads((d/'flash-manifest.json').read_text());[e.update(bytes=len(b),sha256=hashlib.sha256(b).hexdigest()) for e in m['files'] for b in [(d/e['name']).read_bytes()]];(d/'flash-manifest.json').write_text(json.dumps(m,indent=2))"
cd ..
python .\instalar-o-recuperar.py --port COM7
```

- **Guarde `ACCESO-ADMIN-PRIVADO.txt` en privado** y no lo suba al repositorio: el `.gitignore` ya lo excluye.
- `assets-build.py` también regenera las apps, el modelo y las escenas iniciales a partir de los HTML originales de `codigo-fuente/`. Si cambió algo a mano en `littlefs/`, revise el resultado antes de grabarlo.
- `instalar-o-recuperar.py` solo escribe en la placa de la entrega: comprueba su **MAC**. Para otra placa, cambie esa comprobación en el script y en `flash-manifest.json`.
- Estos pasos siguen los scripts de la entrega, pero en esta versión pública no se ejecutaron contra la placa. Pruébelos primero con la placa conectada y un respaldo a mano.
