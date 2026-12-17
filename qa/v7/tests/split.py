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
errors=[]
p.on('pageerror',lambda e: errors.append(str(e)))
p.on('dialog',lambda a:(print(a.message),a.dismiss()))
def cash():
 nav('overview');p.click('.ov2-toggle [data-ov2-view=month]')
 assert p.locator('.sp-flow').is_visible()
 assert '2027-01-12' in p.inner_text('.sp-flow')
 p.click('[data-full]');assert p.locator('details.split-details').evaluate("e=>e.open")
cash()
p.click('[data-to-pockets]')
assert p.locator('[data-suggestion]').first.get_attribute('data-suggestion')=='30000'
p.click('.gear-button:visible');p.click('[data-sp-settings]')
def new(name,val):
 p.click('[data-new]');p.fill('dialog input[name=name]',name)
 p.select_option('dialog [name=rule]','percent');p.fill('dialog [name=value]',val)
 p.click('dialog form button:not([type])')
new('Beach','20');new('Reserve','90')
p.click('[data-up="1"]');p.click('[data-edit="1"]');p.fill('dialog input[name=name]','Trip')
p.click('dialog form button:not([type])')
p.keyboard.press('Escape')
def pockets():
 nav('monthly');p.click('[data-pockets]')
pockets()
def amounts():return p.locator('[data-suggestion]').evaluate_all('els=>els.map(e=>Number(e.dataset.suggestion))')
print(amounts())
assert amounts()==[30000,450000,20000]
p.click('[data-split]');p.locator('dialog input').last.fill('20001')
p.click('[data-confirm]');assert p.locator('dialog').last.is_visible()
p.locator('dialog input').last.fill('15000');p.click('[data-confirm]')
assert sum(amounts())==5000
assert state()['core']['payments']==[]
print('PASS create, edit, order, percentage, partial, excess, no expense')
p.reload();pockets();assert sum(amounts())==5000
p.click('[data-manage]');p.click('[data-archive="1"]');p.keyboard.press('Escape')
assert 'Trip' in p.inner_text('.pk-panel') and sum(amounts())==0
print('PASS archive and persistence')
p.click('[data-v7-trans]');p.click('.core-tabs [data-key=commitments]');p.click('[data-go-pocket]')
assert p.locator('.pk-panel').is_visible()
print('PASS tabs')
for w in [1440,768,390]:
 for theme in ['light','dark']:
  p.set_viewport_size({'width':w,'height':920})
  p.evaluate("theme=>localStorage.setItem('valora.glass.presentation.v1',JSON.stringify({lang:'hu',theme}))",theme)
  p.reload()
  p.click('.ov2-toggle [data-ov2-view=month]')
  assert p.evaluate("document.documentElement.dataset.theme")==theme
  for sel in ['.sp-flow','.pk-panel']:
   if sel=='.pk-panel':p.click('[data-to-pockets]')
   el=p.locator(sel);assert el.is_visible()
   print(w,theme,sel,el.evaluate('e=>[e.clientWidth,e.scrollWidth,e.getBoundingClientRect().right]'))
   assert el.evaluate('e=>e.scrollWidth<=e.clientWidth+1&&e.getBoundingClientRect().right<=innerWidth+1')
   if w==390:el.screenshot(path=theme+sel+'.png')
assert not errors,errors
print('PASS responsive')
assert p.evaluate("""()=>ValoraSettings.coreCommit((s,c)=>{
 const i=Object.keys(c.timing.rules)[0];
 c.timing.openings['2026-12']={date:'2026-12-01',amount:5000};
 c.timing.receipts=[{id:'income1',date:'2026-12-03',categoryId:i,amount:150000},{id:'income2',date:'2026-12-10',categoryId:i,amount:350000}];
 c.timing.overrides['2027-01']={[i]:20};
 delete c.pocketMarks;delete c.split8;
}).ok""")
p.reload()
p.click('.ov2-toggle [data-ov2-view=month]')
def digits(el):return ''.join(c for c in el.inner_text() if c.isdigit())
assert digits(p.locator('.sp-flow .sp-stats strong').nth(1))=='505000'
p.locator('.sp-flow input').evaluate('e=>{e.value=3;e.oninput()}')
assert '155000' in digits(p.locator('.sp-flow output'))
p.click('[data-to-pockets]');assert amounts()==[180000]
assert p.evaluate("""()=>ValoraSettings.coreCommit((s,c)=>{c.timing.overrides={};c.timing.rules={}}).ok""")
p.reload();pockets();assert amounts()==[180000]
assert not errors,errors
print('PASS dated receipts, timeline, delayed and missing income')
p.close()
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
print(p.evaluate("""()=>{const S=ValoraSettings,ids=S.get().years[2026].categories.filter(c=>['saving','investment'].includes(c.group)).map(c=>c.id);return ids.slice(0,2).map((id,n)=>[id,S.changeGoal({id:'goal'+n,name:'Sample'+n,categoryId:id,startYear:2026,opening:n*1000,target:1000,deadline:'2027-12-31',priority:'high'},null),S.setPlan(12,id,500)])}"""))
nav('goals')
print(p.locator('[data-achieved]').count(),p.locator('[data-filter]').count())
for i in [1,0]:
 p.click('[data-filter="'+str(i)+'"]')
 print(p.locator('[data-achieved]:visible').all_text_contents()[0][:60])
nav('monthly');p.click('[data-pockets]');print(p.inner_text('.pk-panel')[-410:])
assert p.locator('[data-row]').count()==2
assert 'Sample1' not in p.inner_text('.pk-panel')
assert 'Sample0' in p.inner_text('.pk-panel')
print('PASS completed goal excluded despite remaining plan')
