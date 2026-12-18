from pathlib import Path
from playwright.sync_api import sync_playwright
import xml.etree.ElementTree as ET
with sync_playwright() as pw:
 b=pw.chromium.launch()
 for width in [1500,390]:
  p=b.new_page(viewport=dict(width=width,height=890),has_touch=width==390)
  p.set_default_timeout(6500)
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.context.set_offline(True)
  p.goto((Path.cwd()/'index.html').as_uri())
  p.evaluate("""()=>{
    const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
    s.rooms=[r];s.cur=r.id;r.w=5;r.l=4;r.h=2.6;r.roof='plano';r.px=r.py=r.level=0;s.walls=[];r.items=[{t:'ventana',x:200,y:0,w:110,d:12,r:0,hz:120}];
    r.ins={p:[{id:'a',t:'cuadro',x:0,y:0,z:140},{id:'b',t:'enc',x:120,y:0,z:30,route:'on',laying:'wall'},{id:'f',t:'fria',x:200,y:400,z:50}],c:[]};
    localStorage['mireforma-v2']=JSON.stringify(d)
  }""")
  def click(i):
   p.locator(i).first.evaluate('e=>e.click()')
   assert not errors,errors
  def tab(key):click('[data-tab="'+key+'"]')
  p.reload();click('#jobOpen')
  assert 'Sin ruta' in p.inner_text('#jobDesk')
  tab('finish')
  assert '20 m²' in p.inner_text('#jobDesk') and 'Coste por capítulo' in p.inner_text('#jobDesk'),errors
  tab('check')
  assert 'circuito' in p.inner_text('#jobDesk')
  tab('buy')
  cost='[data-key="prices"][data-cost="0"]'
  stock='[data-key="have"][data-cost="0"]'
  for field,val in [(cost,'22.25'),(stock,'3')]:
   p.fill(field,val);p.press(field,'Tab')
   assert p.input_value(field)==val,(p.input_value(field),errors)
  click('#jobMissing')
  assert not p.locator(stock).is_visible(),p.locator(stock).evaluate("e=>[e.closest('tr').outerHTML,e.closest('section').className]")
  p.select_option('#jobScope','all')
  assert 'Pintura' in p.inner_text('#jobDesk'),errors
  with p.expect_download() as dl:click('[data-job="csv"]')
  assert 'Pintura' in dl.value.path().read_text(encoding='utf8')
  tab('log')
  click('[data-task="0"]');p.fill('#jobNotes','Revisión A · cotas')
  p.reload();click('#jobOpen');tab('log')
  assert p.is_checked('[data-task="0"]') and p.input_value('#jobNotes')=='Revisión A · cotas',errors
  tab('buy')
  assert p.input_value(stock)=='3' and p.input_value(cost)=='22.25'
  tab('room');click('[data-job="walls"]')
  assert p.locator('.workWall').count()==4
  for ext in ['svg','png']:
   with p.expect_download() as dl:click('[data-wallfile="'+ext+'"]')
   path=dl.value.path()
   if ext=='svg':
    root=ET.parse(path)
    assert 'Ventana' in path.read_text(encoding='utf8')
    assert root.findall('.//{http://www.w3.org/2000/svg}line')
   else:assert path.read_bytes()[:4]==b'\x89PNG'
  assert p.pdf().startswith(b'%PDF')
  click('#insclose');click('#jobOpen');click('[data-point="1"]')
  assert p.input_value('#insx')=='120'
  p.fill('#insx','160');p.press('#insx','Tab')
  click('#jobOpen');tab('log')
  assert p.locator('#jobDesk [role="alert"]').count()==1
  assert not p.is_checked('[data-task="0"]') and p.input_value('#jobNotes')=='Revisión A · cotas'
  print(width,'OK ficha, incidencias, compras, control, persistencia, alzados SVG PNG PDF')
  p.close()
 b.close()


