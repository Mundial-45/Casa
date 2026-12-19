from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch()
 for width in [1550,390]:
  p=b.new_page(viewport=dict(width=width,height=890),has_touch=width==390)
  p.set_default_timeout(10000)
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.context.set_offline(True)
  p.goto((Path.cwd()/'index.html').as_uri())
  p.evaluate("""()=>{
    const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
    s.rooms=[r];s.cur=r.id;r.w=5;r.l=4;r.h=2.6;r.roof='plano';r.px=r.py=r.level=0;s.walls=[];
    s.board={C2:{id:1,amp:16,section:2.5,phases:1,volts:230,pf:1,fs:1,fu:1,iz:14,rho:.0225,length:40}};
    r.items=[{t:'lavabo',x:200,y:250,w:60,d:40,r:0,hz:85,serviceKey:'sink'}];
    r.ins={p:[{id:'p',t:'cuadro',x:0,y:0,z:30},{id:'a',t:'enc',x:300,y:0,z:30,circuit:'C2',watts:1000,route:'on',laying:'wall'},
      {id:'b',t:'enc',x:450,y:0,z:30,circuit:'C2',watts:3000,route:'on',laying:'wall'},
      {id:'s',t:'fria',owner:'sink',x:218,y:270,z:50,calc:{length:10,dia:10,speed:1,friction:.02,local:0,pressure:85,rise:1}},
      {id:'d',t:'desague',owner:'sink',x:230,y:292,z:0,calc:{length:2,fall:4}}],
      c:[{id:'v',k:'red',h:55,laying:'surface',pts:[[0,40],[0,310]]}]};
    localStorage['mireforma-v2']=JSON.stringify(d)
  }""")
  def click(css):
   p.locator(css).first.evaluate('e=>e.click()')
   assert not errors,errors
  def panel():return p.inner_text('#jobDesk')
  def section(s):click('[data-section="'+s+'"]')
  def change(k,v):
   sel='[data-tech="'+k+'"]'
   p.locator(sel).evaluate('(el,v)=>{el.value=v;el.dispatchEvent(new Event("change",{bubbles:true}))}',str(v))
   assert not errors,errors
   assert p.input_value(sel)==str(v)
  p.reload();click('#jobOpen');click('[data-tab="tech"]')
  for text in ['PIA superior a Iz','Demanda superior','6 mm²','Caída superior']:assert text in panel(),(text,panel()[:780])
  section('flow');change('water',2);change('slope',2)
  for text in ['1 UD','32 mm','2 %','1,5 m','Presión fuera','0,1 l/s']:assert text in panel(),(text,panel()[:1000])
  change('pressureClass',1);change('bore1',10);change('bore2',22)
  assert 'Revisar velocidad' in panel() and 'Revisar presión' in panel()
  section('share')
  assert '10,2 m' in panel() and '7,2 m' in panel() and '3 m' in panel(),panel()
  section('walls');change('material0',1);change('thick0',120);change('width0',25);change('depth0',20)
  assert 'Profundidad horizontal mayor de 0 mm' in panel(),panel()
  section('parts');change('stock',2);change('fix',50);change('count',1)
  assert 'Uniones en rectas' in panel() and 'Fijaciones en rectas' in panel()
  section('cuts');change('profile_fuerza',20);change('kerf',2)
  assert '498 mm' in panel() and '500 mm' in panel() and '-700 mm' not in panel(),panel()[:1500]
  click('[data-tab="buy"]')
  assert 'Fijaciones en rectas' in panel()
  p.reload();click('#jobOpen');click('[data-tab="tech"]');section('walls')
  assert p.input_value('[data-tech="depth0"]')=='20'
  assert p.pdf().startswith(b'%PDF')
  if width==1550:
   click('[data-job="model"]')
   assert 'Rozas con medidas (1)' in p.inner_text('#servicePanel'),p.inner_text('#servicePanel')[:550]
   click('#showChases');assert not p.is_checked('#showChases')
   click('#rclose')
  assert not errors,errors
  print(width,'OK potencia, presión, UD, solape, rozas, piezas, guardado y PDF')
  p.close()
 b.close()
