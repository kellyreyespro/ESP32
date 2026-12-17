from pathlib import Path
import littlefs,hashlib,json,csv
root=Path(__file__).resolve().parent
out=root.parent/'compilado';out.mkdir(parents=True,exist_ok=True)
partition=[r for r in csv.reader((root/'firmware'/'luma-partitions.csv').read_text().splitlines()) if r and r[0].strip()=='spiffs'][0]
offset=int(partition[3].strip(),0);size=int(partition[4].strip(),0)
buffer=bytearray(b'\xff'*size)
ctx=littlefs.UserContext(buffer=buffer)
fs=littlefs.LittleFS(context=ctx,mount=False,block_size=4096,block_count=size//4096,read_size=128,prog_size=128,cache_size=512,lookahead_size=128,disk_version=0x00020000)
fs.format();fs.mount()
files=[]
for p in sorted((root/'littlefs').rglob('*')):
 if not p.is_file():continue
 name='/'+p.relative_to(root/'littlefs').as_posix()
 for d in list(p.relative_to(root/'littlefs').parents)[::-1]:
  if str(d)=='.':continue
  try:fs.mkdir('/'+d.as_posix())
  except OSError:pass
 with fs.open(name,'wb') as f:f.write(p.read_bytes())
 files.append({'path':name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
for entry in files:
 with fs.open(entry['path'],'rb') as f:assert hashlib.sha256(f.read()).hexdigest()==entry['sha256']
used=fs.used_block_count*4096
fs.unmount()
blob=bytes(ctx.buffer);assert len(blob)==size
(out/'littlefs.bin').write_bytes(blob)
info=dict(offset=offset,size=size,used=used,free=size-used,sha256=hashlib.sha256(blob).hexdigest(),files=files)
(out/'littlefs-manifest.json').write_text(json.dumps(info,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in info.items() if k!='files'}))
