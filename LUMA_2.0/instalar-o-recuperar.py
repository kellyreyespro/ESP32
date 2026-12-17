from pathlib import Path
import sys,json,hashlib,subprocess,argparse
import esptool,serial.tools.list_ports
p=argparse.ArgumentParser();p.add_argument('--port');p.add_argument('--restore-original',action='store_true');args=p.parse_args()
ROOT=Path(__file__).resolve().parent
if not (ROOT/'compilado').exists():ROOT=ROOT.parents[1]/'outputs'/'LUMA_2.0'
ports=[x.device for x in serial.tools.list_ports.comports() if x.vid==0x10c4 and x.pid==0xea60]
port=args.port or (ports[0] if len(ports)==1 else None)
if not port:raise SystemExit('Indica --port COMx: no se detectó una única ESP32 CP210x.')
esp=esptool.detect_chip(port,115200)
try:
 mac=':'.join(f'{b:02x}' for b in esp.read_mac());assert mac=='48:e7:29:9f:6a:58','La placa no coincide con la respaldada; revisa el destino.'
finally:esp.hard_reset();esp._port.close()
if args.restore_original:
 f=ROOT/'backup-original'/'flash-original-completa.bin';info=json.loads((f.parent/'identificacion-y-respaldo.json').read_text());assert hashlib.sha256(f.read_bytes()).hexdigest()==info['sha256'];files=[('0x0',str(f))]
else:
 d=ROOT/'compilado';manifest=json.loads((d/'flash-manifest.json').read_text());files=[]
 for entry in manifest['files']:
  f=d/entry['name'];assert hashlib.sha256(f.read_bytes()).hexdigest()==entry['sha256'];files.append((hex(entry['offset']),str(f)))
command=[sys.executable,'-m','esptool','--chip','esp32','--port',port,'--baud','460800','--before','default-reset','--after','hard-reset','write-flash','-z','--flash-mode','dio','--flash-freq','40m','--flash-size','4MB']
for pair in files:command.extend(pair)
subprocess.run(command,check=True)
