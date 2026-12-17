from pathlib import Path
import requests,subprocess,time,json,re,concurrent.futures
root=Path(__file__).resolve().parent;out=root.parents[1]/'outputs'/'LUMA_2.0';log=[]
def wifi(name):subprocess.run(['netsh','wlan','connect','name='+name],capture_output=True,check=True)
s=requests.Session();s.trust_env=False
def api(path,body=None):
 for n in range(5):
  r=s.request('GET' if body is None else 'POST','http://4.3.2.1/api/'+path,json=body,timeout=8)
  if r.status_code!=503:break
  time.sleep(.2)
 r.raise_for_status();return r.json()
try:
 time.sleep(3);wifi('LUMA');time.sleep(3);before=api('status')
 pin=re.search(r': (\d{6})',(out/'ACCESO-ADMIN-PRIVADO.txt').read_text()).group(1);s.headers['Authorization']='Bearer '+api('auth',{'pin':pin})['token']
 backup=api('backup');(out/'backup-antes-correccion-destellos'/'configuracion-conservada.json').write_text(json.dumps(backup,ensure_ascii=False,indent=2),encoding='utf-8')
 def reads():
  client=requests.Session();client.trust_env=False
  for n in range(30):
   r=client.get('http://4.3.2.1/api/'+['config','scenes','user-interface'][n%3],timeout=8);r.raise_for_status();time.sleep(.03)
  client.close()
 with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
  future=pool.submit(reads)
  for i in range(18):
   color=['#ff0000','#00ff00','#0000ff'][i%3]
   api('preview',{'scene':{'name':'Prueba cambio '+str(i),'mode':'paint','pixels':[color]*150,'steps':[],'bri':5,'loop':False}})
   time.sleep(.09);state=api('status');assert state['bootId']==before['bootId'];assert all(c==color for c in state['frame']),str(set(state['frame']));log.append({'change':i+1,'color':color,'confirmed':True})
  future.result()
 scene={'name':'Recorrido azul de comprobación','mode':'sequence','bri':5,'loop':True,'steps':[{'type':'travel','unit':'layer','from':1,'to':43,'time':2,'color':'#0000ff','width':20},{'type':'travel','unit':'layer','from':43,'to':1,'time':2,'color':'#0000ff','width':20}]}
 api('preview',{'scene':scene});time.sleep(.2);last=api('status');assert last['bootId']==before['bootId'];assert last['gpio']==23 and last['leds']==150 and last['maxCurrentMa']==1000 and last['brightness']==5
 assert api('backup')==backup,'Cambió algún recurso persistente durante la prueba'
 log.append({'test':'configuracion_preservada_sin_reinicio','passed':True,'bootId':last['bootId'],'currentLimit':last['maxCurrentMa'],'freeHeap':last['freeHeap']})
 print('18 cambios RGB y 30 consultas simultáneas confirmados; sin reinicio ni cambios persistentes. Recorrido azul activo.',flush=True)
finally:
 wifi('TuCanalOnline');s.close();(out/'pruebas'/'correccion-destellos-prueba.json').write_text(json.dumps(log,indent=2),encoding='utf-8')
