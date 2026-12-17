"""Two Chromium contexts. Replay a verified staging shell and relay real API requests over curl. Synthetic, new staging code on stdin."""
from check import browser
base='https://valora-v7-rc17.sandoralattyani.workers.dev' if len(__import__('sys').argv)>1 else 'http://127.0.0.1:8765'
from pathlib import Path
import subprocess,sys,secrets,json
code=sys.stdin.readline().strip() if base.startswith('https') else 'a'*64
assert len(code)==64
key=secrets.token_hex(32)
shell=subprocess.check_output(['curl','-fsS','--max-time','35',base+'/'])
assert shell==Path('server/app.html').read_bytes()
statuses=[]
def route(r):
 req=r.request
 if req.url==base+'/':return r.fulfill(body=shell,content_type='text/html; charset=utf-8')
 if not req.url.startswith(base+'/api/v2/'):return r.abort()
 if not req.frame.page.context.is_online:return r.abort()
 config=''
 for k in ['authorization','content-type','x-valora','origin']:
  if k in req.headers:config+='header = '+json.dumps(k+': '+req.headers[k])+'\n'
 if req.post_data:config+='data = '+json.dumps(req.post_data)+'\n'
 out=subprocess.run(['curl','--max-time','20','-sS','-X',req.method,'-w','\n%{http_code}',req.url,'--config','-'],input=config.encode(),capture_output=True)
 body,_,status=out.stdout.rpartition(b'\n')
 print(req.method,req.url.split('/')[-1],status.decode(),flush=True)
 statuses.append(status.decode())
 if out.returncode:return r.abort()
 r.fulfill(status=int(status),body=body,content_type='application/json')
def login(first=False):
 ctx=browser.new_context(service_workers='block');ctx.is_online=True
 ctx.route('**/*',route);p=ctx.new_page();p.set_default_timeout(25000)
 p.goto(base+'/');p.click('#v-cloud > summary')
 if first:p.fill('#v-code',code)
 p.fill('#v-key',key)
 with p.expect_navigation():p.click('[data-v=activate]' if first else '[data-v=login]')
 return p
def save(p,n):
 assert p.evaluate("n=>ValoraSettings.coreCommit((s,c)=>{c.split8={defs:[{id:'u_trip',name:'Trip',priority:2,icon:3,color:'#D7E9FF',rule:'fixed',value:100,target:100,due:'',archived:false}],months:{'2026-12':{u_trip:n}}};c.pocketMarks={[`rent:2027-01-12`]:n*10000}}).ok",n)
def wait_rev(p,n):
 p.wait_for_function('n=>JSON.parse(localStorage.getItem(Vault.key+".base")||"{}").rev===n',arg=n)
def check(p,n):
 p.wait_for_function('n=>window.ValoraSettings?.get().core?.split8?.months?.["2026-12"]?.u_trip===n&&window.ValoraSettings?.get().core?.pocketMarks?.[`rent:2027-01-12`]===n*10000',arg=n)
a=login(True);a.wait_for_function("document.querySelector('[data-v-status]')?.textContent.includes('Checked')")
save(a,1);wait_rev(a,1)
b=login();check(b,1)
b.context.is_online=False;b.context.set_offline(True)
save(b,2);b.wait_for_timeout(2000)
b.context.is_online=True;b.context.set_offline(False);wait_rev(b,2)
save(a,3)
a.wait_for_function("document.querySelector('[data-v-status]')?.textContent.includes('differ')")
check(a,3);check(b,2)
assert any('409' in x for x in statuses)
b.click('#v-cloud > summary');b.click('#v-cloud details summary');b.fill('#v-verify',key);b.fill('#v-erase','ERASE');b.on('dialog',lambda d:d.accept())
with b.expect_navigation():b.click('[data-v=erase]')
assert statuses[-1]=='200'
print('PASS API, two browser profiles, offline edit, retry, stale conflict, erase')
