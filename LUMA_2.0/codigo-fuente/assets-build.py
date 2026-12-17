from pathlib import Path
import re,base64,gzip,json,hashlib,secrets,shutil
ROOT=Path(__file__).resolve().parent
OUT=ROOT.parent
FS=ROOT/'littlefs'; AS=FS/'www'/'assets'; AS.mkdir(parents=True,exist_ok=True)
def write(path,data):
 path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data if isinstance(data,bytes) else data.encode('utf-8'))
def js(path,data):write(path,json.dumps(data,ensure_ascii=False,separators=(',',':')))
models=[]; manifest=[]
for role,name in [('programador','studio'),('usuario','control')]:
 html=(ROOT/(name+'-original.html')).read_text(encoding='utf-8')
 model=re.search(r"const MODEL64='([^']+)'",html).group(1); blob=base64.b64decode(model);models.append(hashlib.sha256(blob).hexdigest());write(AS/'model.bin',blob)
 html=html.replace("const MODEL64='"+model+"';",'')
 html=re.sub(r"const QR='[^']+';",'',html)
 html=html.replace("'data:image/png;base64,'+QR","'/assets/qr-control.png'")
 html=html.replace('Conéctate al Wi-Fi del ESP32 y escanea. Requiere Luma instalada en /luma.htm.','Conéctate a la red abierta LUMA y escanea este QR para abrir LUMA Control.')
 html=html.replace("Uint8Array.from(atob(MODEL64),c=>c.charCodeAt(0))","new Uint8Array(await (await fetch('/assets/model.bin')).arrayBuffer())")
 def asset(m):
  typ,enc=m.group(1),m.group(2);data=base64.b64decode(enc);ext={'png':'png','jpeg':'jpg','svg+xml':'svg','webp':'webp'}.get(typ,'bin');f=hashlib.sha256(data).hexdigest()[:16]+'.'+ext;write(AS/f,data);return '/assets/'+f
 html=re.sub(r'data:image/(png|jpeg|svg\+xml|webp);base64,([A-Za-z0-9+/=]+)',asset,html)
 # Preserve scene identity and every format across the two original editors.
 html=html.replace('return{name:d.name.slice(0,80),','return{id:d.id,owner:d.owner,revision:d.revision,own:d.own===true,parallel:d.parallel===true,name:d.name.slice(0,80),')
 if role=='usuario':
  html=html.replace("const types={rise:","const types={snapshot:'Fotograma personalizado',rise:")
  html=html.replace("level:integer(s.level,0,100,100)}}","level:integer(s.level,0,100,100),frame:s.type==='snapshot'?cleanFrame(s.frame):undefined}}")
  html=html.replace('function applyStep(p,s,f){',"function applyStep(p,s,f){if(s.type==='snapshot'){let target=cleanFrame(s.frame);for(let j=0;j<p.length;j++)p[j]=isVisible(j+1)?mix(p[j],dim(target[j],s.level/100),f):black;return p;}")
 html=html.replace('Control 1.8','Control 2.0').replace('Studio 1.8','Studio 2.0')
 html=html.replace('</head>','<link rel="stylesheet" href="/assets/luma2.css"></head>')
 html=html.replace('</body>','<script src="/assets/luma2.js"></script></body>')
 write(FS/'www'/(role+'.html.gz'),gzip.compress(html.encode(),compresslevel=9,mtime=0))
 write(OUT/'interfaces'/(role+'.html'),html)
 manifest.append({'role':role,'htmlBytes':len(html.encode()),'gzipBytes':(FS/'www'/(role+'.html.gz')).stat().st_size})
assert len(set(models))==1,'Los modelos originales no coinciden: no sobrescribir'
for role,name in [('Control','control'),('Studio','studio')]:
 p=OUT/'QR'/('LUMA-'+role+'.png')
 if p.exists():shutil.copy2(p,AS/('qr-'+name+'.png'))
for f in ['luma2.js','luma2.css']:
 if (ROOT/f).exists():write(AS/(f+'.gz'),gzip.compress((ROOT/f).read_bytes(),compresslevel=9,mtime=0))
DATA=FS/'data';DATA.mkdir(exist_ok=True)
config={'total':150,'gpio':23,'type':'WS281x','order':'GRB','maxCurrentMa':1000,'visible':150,'first':1,'placement':'head','reverse':False,'density':30,'cm':500,'cap':5,'ma':55,'interval':150,'overrides':{},'mappingCalibrated':False}
def step(t,a=1,b=43,c='#ffe1a0',seconds=5):return dict(type=t,unit='layer',**{'from':a,'to':b},time=seconds,color=c,color2='#75a8ff',width=20,cycles=1,level=100)
scenes=[]
for id,name,steps in [('travel','Luz viajera',[step('travel'),step('travel',43,1)]),('rise','Ascendente',[step('rise')]),('down','Descendente',[step('rise',43,1)]),('solid','Luz fija',[step('zone')]),('rainbow','Arcoíris',[step('rainbow')]),('pulse','Respiración',[step('pulse')]),('blink','Parpadeo',[step('blink')])]:
 scenes.append(dict(id=id,name=name,owner='system',own=False,mode='sequence',steps=steps,bri=5,color='#ffe1a0',loop=True,repeat=0,finish='keep',parallel=False))
values={'config':config,'scenes':scenes,'startup':{'sceneId':'travel','brightness':5,'color':'#ffe1a0','speed':1,'direction':'forward','loop':True,'duration':0,'finish':'keep'},'user-interface':{'theme':'dark','initialPage':'ambientes','brightnessLimit':5,'permissions':{'lighting':True,'colors':True,'customDesigns':True,'startup':True},'buttons':[dict(id='btn-'+s['id'],name=s['name'],icon='✦',color=s['color'],sceneId=s['id'],action='scene',visible=True,favorite=s['id']=='travel',category='Ambientes') for s in scenes]}}
for key,value in values.items():
 if not (DATA/(key+'.json')).exists():js(DATA/(key+'.json'),dict(revision=1,value=value))
private=OUT/'ACCESO-ADMIN-PRIVADO.txt'
if not (DATA/'admin.json').exists():
 pin=''.join(secrets.choice('0123456789') for _ in range(6));salt=secrets.token_hex(16);js(DATA/'admin.json',{'salt':salt,'hash':hashlib.sha256((salt+pin).encode()).hexdigest()});write(private,'PIN administrativo de LUMA Studio: '+pin+'\nGuárdalo de forma privada. La red Wi-Fi LUMA no tiene contraseña.\n')
backup=OUT/'backup-original'/'filesystem'
cfg=json.loads((backup/'cfg.json').read_text());cfg['id'].update(name='LUMA',mdns='luma');cfg['ap'].update(ssid='LUMA',pskl=0,behav=2,hide=0,ip=[4,3,2,1]);cfg['nw']['ins']=[dict(ssid='',pskl=0,bssid='',ip=[0,0,0,0],gw=[0,0,0,0],sn=[0,0,0,0])];cfg['def'].update(ps=0,on=False,bri=13);cfg['if']['live']['en']=False;cfg['if']['sync']['recv']={k:False for k in cfg['if']['sync']['recv']};cfg['if']['nodes'].update(list=False,bcast=False);cfg['ota'].update(lock=True,**{'lock-wifi':True,'aota':False});cfg['hw']['btn']['ins']=[];js(FS/'cfg.json',cfg)
js(FS/'wsec.json',{'nw':{'ins':[{'psk':''}]},'ap':{'psk':''},'ota':{'pwd':secrets.token_hex(16)}})
shutil.copy2(backup/'presets.json',FS/'presets.json')
js(OUT/'configuracion-inicial.json',values)
js(OUT/'interfaces'/'assets-manifest.json',{'sharedModelSHA256':models[0],'originalModelPreserved':True,'pages':manifest,'fsFileBytes':sum(p.stat().st_size for p in FS.rglob('*') if p.is_file())})
print(json.dumps(manifest));print('FS files bytes',sum(p.stat().st_size for p in FS.rglob('*') if p.is_file()))
