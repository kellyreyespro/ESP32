from pathlib import Path
import requests,subprocess,time,json,re,traceback,gzip,hashlib
ROOT=Path(__file__).resolve().parent;OUT=ROOT.parents[1]/'outputs'/'LUMA_2.0'
result=[];s=requests.Session();s.trust_env=False;s.headers.update({'X-Luma-Session':'test-session-luma2-20261216','X-Luma-Operator':'Prueba tecnica'})
def log(name,ok,detail=None):
 result.append(dict(test=name,passed=bool(ok),detail=detail));print(name,':',ok,flush=True)
def call(path,method='GET',data=None,expected=200):
 for attempt in range(5):
  r=s.request(method,'http://4.3.2.1'+path,json=data,timeout=15)
  if r.status_code!=503:break
  time.sleep(.3*(attempt+1))
 assert r.status_code==expected,(path,r.status_code,r.text[:300]);time.sleep(.06);return r
def api(name,method='GET',data=None,expected=200):return call('/api/'+name,method,data,expected).json()
def connect(name):subprocess.run(['netsh','wlan','connect','name='+name,'interface=Wi-Fi'],capture_output=True,check=True)
xml='''<?xml version="1.0"?><WLANProfile xmlns="http://www.microsoft.com/networking/WLAN/profile/v1"><name>LUMA</name><SSIDConfig><SSID><name>LUMA</name></SSID></SSIDConfig><connectionType>ESS</connectionType><connectionMode>manual</connectionMode><MSM><security><authEncryption><authentication>open</authentication><encryption>none</encryption><useOneX>false</useOneX></authEncryption></security></MSM></WLANProfile>'''
(ROOT/'wifi-LUMA.xml').write_text(xml);subprocess.run(['netsh','wlan','add','profile','filename='+str(ROOT/'wifi-LUMA.xml'),'user=current'],capture_output=True,check=True)
try:
 time.sleep(3);connect('LUMA');deadline=time.monotonic()+35
 while True:
  try:state=api('status');break
  except Exception:
   if time.monotonic()>deadline:raise
   connect('LUMA');time.sleep(1)
 log('estado_arranque_real',state['luma']=='2.0' and state['leds']==150 and state['gpio']==23,state)
 log('luz_viajera_nativa',state['sceneId']=='travel' and state['running'] and state['brightness']==5)
 iface=subprocess.run(['netsh','wlan','show','interfaces'],capture_output=True).stdout.decode(errors='replace');log('wifi_LUMA_abierta',bool(re.search(r'SSID\s*:\s*LUMA\s*$',iface,re.M)) and ('Abierta' in iface or 'Open' in iface),iface)
 for role in ['usuario','programador']:
  r=call('/'+role);local=(OUT/'interfaces'/(role+'.html')).read_bytes();log('html_'+role,r.content==local,{'bytes':len(r.content),'gzip':r.headers.get('Content-Encoding')})
 r=call('/assets/model.bin');log('modelo_original_en_placa',hashlib.sha256(r.content).hexdigest()==json.loads((OUT/'interfaces/assets-manifest.json').read_text())['sharedModelSHA256'])
 for path in ['/data/admin.json','/wsec.json','/edit','/settings','/json/cfg']:
  log('ruta_privada_'+path,call(path,expected=404).status_code==404)
 call('/api/stop',expected=405);log('mutacion_GET_bloqueada',True)
 cfg=api('config');api('config','PATCH',cfg,401);log('config_sin_PIN_bloqueada',True)
 pin=re.search(r': (\d{6})',(OUT/'ACCESO-ADMIN-PRIVADO.txt').read_text()).group(1)
 auth=api('auth','POST',{'pin':pin});s.headers['Authorization']='Bearer '+auth['token'];log('PIN_administrativo_real',bool(auth['token']))
 r=api('config','PATCH',{'revision':0,'value':cfg['value']},409);log('conflicto_revision_409',r['revision']==cfg['revision'])
 startup=api('startup');ui=api('user-interface');scenes=api('scenes')
 for res,doc in [('startup',startup),('user-interface',ui)]:
  v=json.loads(json.dumps(doc['value']));
  if res=='startup':v['sceneId']='rainbow'
  else:v['buttons'].append(dict(id='test-btn',name='Prueba sincronizacion',icon='*',color='#1266ff',sceneId='travel',action='scene',visible=True,category='Pruebas'))
  new=api(res,'PUT',{'revision':doc['revision'],'value':v});got=api(res);log('guardado_'+res,got==new and got['revision']==doc['revision']+1)
  api(res,'PUT',{'revision':new['revision'],'value':doc['value']})
 # Actual native engine test endpoint does not change live lighting.
 for t in ['travel','rise','fall','pulse','rainbow','blink','bounce','wave','aurora','fire','sunset','sparkle','center','edges','breathecolor','comettail','fade','fadeoff','zone','off','hold','gradient','twinkle','snapshot']:
  st=dict(type=t,unit='layer',**{'from':1,'to':43},time=5,color='#ff0000',color2='#0000ff',width=20,cycles=1,level=100)
  if t=='snapshot':st['frame']=['#00ff00']*150
  d=api('render-test','POST',{'scene':dict(name='test',mode='sequence',steps=[st],loop=False,bri=5),'time':2.5});log('motor_'+t,len(d['frame'])==150)
 a=api('status');time.sleep(.8);b=api('status');log('fotogramas_cambian_sin_navegador',a['frame']!=b['frame'] and a['bootId']==b['bootId'])
 api('time','POST',{'epoch':int(time.time()*1000)})
 import websocket
 ws=websocket.create_connection('ws://4.3.2.1/ws',timeout=5,http_proxy_host=None);messages=[]
 for i in range(4):
  item=json.loads(ws.recv());messages.append(item)
  if 'luma'in item:break
 log('websocket_estado_real',any('luma'in x for x in messages));ws.send('{"on":false,"bri":255}');reply=ws.recv();log('websocket_legacy_bloqueado','error'in reply);ws.close()
 state=api('health');log('salud_final_sin_reinicio',state['bootId']==a['bootId'],state)
except Exception as e:
 log('excepcion',False,str(e));traceback.print_exc()
finally:
 (OUT/'pruebas').mkdir(exist_ok=True);(OUT/'pruebas'/('prueba-dispositivo-'+str(int(time.time()))+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');connect('TuCanalOnline')
