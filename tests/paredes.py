from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch()
 for width in [1500,390]:
  p=b.new_page(viewport=dict(width=width,height=890),has_touch=width==390)
  p.set_default_timeout(5000)
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.context.set_offline(True)
  p.goto((Path.cwd()/'index.html').as_uri())
  p.evaluate("""()=>{
    const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
    s.rooms=[r];s.cur=r.id;r.w=5;r.l=4;r.h=2.6;r.roof='plano';r.calc={ceilingDrop:20};r.px=r.py=r.level=0;s.walls=[];r.items=[];
    r.ins={p:[{id:'a',t:'cuadro',x:0,y:180,z:140},{id:'b',t:'enc',x:500,y:180,z:30},{id:'n',t:'switchred',x:0,y:200,z:120,hubId:'sw',poeW:12},{id:'u',t:'camara',x:500,y:280,z:200,sourceHub:'sw',poeW:18,cat5e:true},{id:'f',t:'fria',x:200,y:0,z:50},{id:'e',t:'entrada',x:200,y:400,z:50}],c:[]};
    localStorage['mireforma-v2']=JSON.stringify(d)
  }""")
  def click(i):p.locator('#'+i).evaluate('e=>e.click()')
  def state():return p.evaluate("()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i]}")
  def lines():return state()['rooms'][0]['ins']['c']
  def elec():return next(l for l in lines() if l['k']=='fuerza')
  p.reload()
  click('insbtn');click('insauto')
  assert p.input_value('[data-laying="0"]')=='wall',errors
  click('acceptPaths')
  assert {l['k'] for l in lines()}=={'fuerza','red5e','tfria'},lines()
  for l in lines():
   for (x,y),(u,v) in zip(l['pts'],l['pts'][1:]):
    assert x==u and x in [0,500] or y==v and y in [0,400],l
  for mode,h in [('ceiling',260),('floor',0),('void',250),('mixed',30),('surface',30),('wall',30)]:
   p.select_option('[data-laying="0"]',mode)
   click('acceptPaths')
   assert elec()['h']==h and elec()['laying']==mode,lines()
  p.fill('#routeWaste','15');p.press('#routeWaste','Tab')
  assert state()['installWaste']==15
  click('inswalls')
  assert p.locator('#insprint svg').count()==4 and p.locator('#insprint line').count()>0,errors
  assert p.pdf().startswith(b'%PDF')
  click('insclose');click('insnet')
  assert 'Potencia insuficiente' in p.inner_text('#netEditor')
  click('insclose')
  p.reload();click('insbtn')
  assert state()['installWaste']==15
  assert elec()['laying']=='wall'
  target=p.locator('#inslayer > g').nth(1)
  if width==390:target.tap(force=True)
  else:target.click(force=True)
  before=len(state()['rooms'][0]['ins']['p'])
  click('insdup')
  assert len(state()['rooms'][0]['ins']['p'])==before+1,(before,errors,[q['t'] for q in state()['rooms'][0]['ins']['p']])
  p.select_option('#inswall',index=3)
  assert state()['rooms'][0]['ins']['p'][-1]['y']==0
  click('undo')
  assert state()['rooms'][0]['ins']['p'][-1]['y']!=0
  click('redo')
  assert state()['rooms'][0]['ins']['p'][-1]['y']==0
  click('insmaps')
  for layer,count in [('Enchufes',2),('Cuadros',0),('Canalizaciones',4),('Iluminación',0)]:
   p.select_option('#mapLayer',label=layer)
   assert p.locator('#mapPreview polyline').count()==count,(layer,lines())
  assert not errors,errors
  print(width,'OK paredes, alturas, materiales, PDF, PoE, copia y reapertura')
  p.close()
 b.close()

