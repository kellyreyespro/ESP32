from pathlib import Path
import hashlib,json,shutil
root=Path(__file__).resolve().parent;out=root.parent/'compilado';build=root/'firmware'/'.pio'/'build'/'luma2'
for f in ['firmware.bin','partitions.bin','bootloader.bin']:
 shutil.copy2(build/f,out/f)
shutil.copy2(Path.home()/'p2/packages/framework-arduinoespressif32/tools/partitions/boot_app0.bin',out/'boot_app0.bin')
assert (out/'firmware.bin').stat().st_size<0x140000
manifest={'chip':'esp32','flashBytes':0x400000,'mac':'48:e7:29:9f:6a:58','files':[]}
for f,offset in [('bootloader.bin',0x1000),('partitions.bin',0x8000),('boot_app0.bin',0xe000),('firmware.bin',0x10000),('littlefs.bin',0x290000)]:
 data=(out/f).read_bytes();manifest['files'].append({'name':f,'offset':offset,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
(out/'flash-manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8');print('Compilado y archivos preparados; no se ha escrito la placa desde este script.')
