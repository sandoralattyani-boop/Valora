from check import *
from pathlib import Path
import json
p=browser.new_page()
p.set_default_timeout(4000)
p.on('pageerror',lambda e: print('ERROR',str(e)[:150]))
p.clock.set_fixed_time('2026-12-17T12:00:00Z')
p.add_init_script("""localStorage.setItem('valora.preview.mode','empty');localStorage.setItem('valora.journey.v1',JSON.stringify({stage:'done'}));localStorage.setItem('valora.experience.v1','signature')""")
p.goto(url)
assert p.evaluate("""()=>{const S=ValoraSettings,y=S.get().years[2026],i=y.categories.find(c=>c.group==='income').id,f=y.categories.find(c=>c.group==='fixed').id;
return S.setAmount(12,i,500000)&&S.setPlan(12,i,510000)&&S.createNextYear(2027)&&S.setPlan(1,i,150000)&&S.selectExistingYear(2026)&&S.coreCommit((s,c)=>{s.currency='HUF';c.timing={rules:{[i]:5},overrides:{},openings:{},receipts:[]};c.commitments.push({id:'rent',categoryId:f,name:'Rent',amount:180000,start:'2027-01-12',end:'',frequency:'once',wishId:'',schedule:[]})}).ok}""")
assert p.evaluate('Object.values(ValoraSettings.get().years[2027].records[12].plan).includes(510000)')
p.reload()
def state():return p.evaluate('ValoraSettings.get()')
def nav(k):p.locator('[data-id='+k+']:visible').first.click()
for year,plan in [(2027,150000),(2026,510000)]:
 p.locator('[data-ov2-year]').click()
 p.locator('#vl-choices button').filter(has_text=str(year)).click()
 assert state()['year']==year
 for view in ['annual','month']:
  p.locator('.ov2-toggle [data-ov2-view='+view+']').click()
  t=p.locator('.ov2-grid:visible').first.inner_text()
  print(year,view,t[:180],p.evaluate("ValoraData.get('empty').months.map(r=>ValoraBudget.model(ValoraData.get('empty'),r.month).income)"))
  assert (660000 if year==2027 else 510000)==int(p.evaluate("ValoraData.get('empty').months.reduce((a,r)=>a+ValoraBudget.model(ValoraData.get('empty'),r.month).income,0)"))
  assert str(int(p.evaluate("ValoraData.get('empty').months.reduce((a,r)=>a+ValoraBudget.model(ValoraData.get('empty'),r.month).income,0)")) if view=='annual' else plan) in ''.join(x for x in t if x.isdigit())
  if year==2026:assert '500000' in ''.join(x for x in t if x.isdigit())
print('PASS year, plan vs actual')
def pockets():
 nav('monthly');p.click('[data-pockets]')
def suggest(n):assert p.locator('[data-suggestion]').first.get_attribute('data-suggestion')==str(n)
pockets();print(p.locator('.pk-panel').inner_text()[:250]);suggest(30000)
before=state()
for _ in range(2):
 p.click('[data-row="0"]');p.fill('dialog.sp input','10000');p.click('[data-confirm]');suggest(20000)
 after=state()
 assert after['core'].pop('pocketMarks')=={'rent:2027-01-12':10000}
 assert before==after
p.reload();pockets();suggest(20000)
print('PASS reserve, repeat, reload, no payment')
p.locator('.gear-button:visible').first.click()
p.locator('#v-cloud > summary').click()
assert p.locator('#v-key').is_visible()
p.locator('#v-cloud > summary').click()
print('PASS cloud panel in settings')
with p.expect_download() as dl:p.locator('[data-export]').evaluate('b=>b.click()')
f=dl.value.path()
assert json.loads(f.read_text())==state()
p.evaluate('ValoraSettings.coreCommit((s,c)=>{c.pocketMarks={}})')
assert not state()['core']['pocketMarks']
p.on('dialog',lambda d:d.accept())
p.set_input_files('#set-file',f)
p.wait_for_function('ValoraSettings.get().core.pocketMarks["rent:2027-01-12"]===10000')
assert json.loads(f.read_text())==state()
p.reload();pockets();suggest(20000)
print('PASS export import')
p.evaluate('navigator.serviceWorker.ready.then(()=>true)')
p.reload()
assert p.evaluate('!!navigator.serviceWorker.controller')
p.context.set_offline(True)
p.reload();pockets();suggest(20000)
p.click('[data-row="0"]');p.fill('dialog.sp input','15000');p.click('[data-confirm]');suggest(15000)
p.context.set_offline(False);p.reload();pockets();suggest(15000)
assert state()['core']['payments']==[]
print('PASS service worker offline reload and online persistence')
