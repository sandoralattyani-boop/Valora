from check import browser,url
import json,re
def fresh(lang='hu',width=1440):
 p=browser.new_page(viewport={'width':width,'height':920},has_touch=width<500)
 p.clock.set_fixed_time('2026-02-18T12:00:00Z')
 p.set_default_timeout(4500)
 p.on('pageerror',lambda e: print('ERROR',str(e)[:120]))
 p.add_init_script("localStorage.setItem('valora.preview.mode','empty');localStorage.setItem('valora.journey.v1',JSON.stringify({stage:'done'}));localStorage.setItem('valora.glass.presentation.v1',JSON.stringify({lang:'"+lang+"',theme:'light'}))")
 p.goto(url)
 return p
p=fresh()
out=p.evaluate("""()=>{
const S=ValoraSettings,D=()=>ValoraData.get('empty'),R=ValoraReflection;
const cats=S.get().years[2026].categories,ids=g=>cats.filter(c=>c.group===g).map(c=>c.id),[i,j]=ids('income'),[f]=ids('fixed');
if(!j)return ids('income');
for(let m=1;m<=12;m++){if(!S.setPlan(m,i,500000)||!S.setPlan(m,j,100000))throw Error('plan')}
if(!S.setAmount(1,i,500000)||!S.setAmount(1,j,50000)||!S.changeTransaction('expense',null,null,{id:'cost',amount:550000,note:'synthetic',categoryId:f,date:'2026-01-11'}))throw Error('actual');
const res=S.coreCommit((s,c)=>{s.currency='HUF';c.timing={rules:{[i]:3,[j]:9},overrides:{},openings:{'2026-01':{date:'2026-01-01',amount:0}},receipts:[{id:'one',date:'2026-01-03',categoryId:i,amount:500000},{id:'two',date:'2026-01-09',categoryId:j,amount:50000}]}});
if(!res.ok)throw Error(res.error);
R.close(D(),1,{rating:4,answers:['','','']});
const d=D(),x=ValoraCommercial.cashModel(d,1),p=ValoraTiming.projection(d,1);
return [R.month(d,1).valid,x.b.income,x.r.income,x.r.expenses.reduce((s,e)=>s+e.amount,0),x.recorded,p.end,d.months.reduce((s,r)=>s+ValoraBudget.model(d,r.month).income,0)]
}""")
print('closed, plan, actual, costs, residual, cash close, annual',out)
assert out==[True,600000,550000,550000,0,0,7200000]
def nav(k):p.locator('[data-id='+k+']:visible').first.click()
p.reload();nav('budget');p.click('[data-ap-view=annual]')
income=p.locator('.ap-forecast-rows b').first.inner_text()
print('annual estimate',income)
assert re.sub(r'\D','',income)=='7150000'
print('PASS annual')
p=fresh()
wealth=p.evaluate("""()=>{const S=ValoraSettings, D=()=>ValoraData.get('empty'),[from,to]=S.get().years[2026].categories.filter(x=>x.group==='saving').map(c=>c.id),value=()=>ValoraWealth.models('empty',D(),1).reduce((s,c)=>s+c.value,0);
S.coreCommit(s=>s.currency='HUF');S.setAmount(1,from,500000);const n=value(),ok=S.changeTransaction('transfer',null,null,{id:'move',amount:50000,date:'2026-01-11',note:'synthetic',from,to});return [ok,n,value(),D().months[0].transfers.length,D().months[0].expenses.length]}""")
print('transfer, before, after, count, expenses',wealth)
assert wealth==[True,500000,500000,1,0]
print('PASS transfer')
for lang,words in {'hu':['Banki zsebek','Elkülöníthető'],'en':['Bank pockets','Available'],'de':['Banktöpfe','Verfügbar']}.items():
 for width in [390,1440]:
  p=fresh(lang,width);p.click('.ov2-toggle [data-ov2-view=month]')
  assert p.locator('.sp-flow').is_visible()
  p.locator('[data-to-pockets]').tap() if width==390 else p.click('[data-to-pockets]')
  txt=p.inner_text('.pk-panel')
  print(lang,width,txt[:85].replace('\n',' '))
  assert all(t in txt for t in words)
  nav('monthly');p.click('[data-v7-trans]');p.click('.core-tabs [data-key=commitments]')
  assert p.locator('[data-go-pocket]').is_visible()
  p.close()
print('PASS languages')
