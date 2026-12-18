from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args): pass

server=ThreadingHTTPServer(('127.0.0.1',0),Quiet)
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch()
 for width in [1600,390]:
  p=b.new_page(viewport=dict(width=width,height=920))
  p.set_default_timeout(4000)
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.goto('http://127.0.0.1:%s/'%server.server_port)
  p.evaluate('navigator.serviceWorker.ready.then(()=>true)')
  p.evaluate("""()=>{
    const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i];
    s.rooms=s.rooms.slice(0,1);
    const r=s.rooms[0];r.items=[];s.cur=r.id;
    r.ins={p:[{id:'a',t:'cuadro',x:20,y:20},{id:'b',t:'enc',x:90,y:90},{id:'c',t:'techo',x:100,y:100}],
    c:[{id:'d',auto:true,from:'a',to:'b',k:'fuerza',pts:[[20,20],[20,90],[85,90]]},{id:'e',k:'luz',pts:[[20,20],[20,100],[100,100]]}]};
    localStorage['mireforma-v2']=JSON.stringify(d)
  }""")
  def show():
   p.reload()
   p.click('#insbtn')
   p.locator('#inscircuits').evaluate('el=>el.click()')
  show()
  def change(selector,value):
   el=p.locator(selector)
   el.fill(value)
   el.press('Tab')
  p.select_option('[data-circuit-index="0"]','C13')
  change('[data-load="0"]','1200')
  for key in ['C13','C1']:
   change('[data-board="'+key+'"][data-field="id"]','1')
  assert 'exclusivo' in p.inner_text('#circuit-summary')
  change('[data-board="C13"][data-field="id"]','2')
  assert 'exclusivo' not in p.inner_text('#circuit-summary')
  p.select_option('[data-board="C13"][data-field="phases"]','1')
  for key,val in [('volts','230'),('pf','1'),('fs','0.5'),('fu','1'),('amp','16'),('section','2.5'),('rho','0.02'),('length','25'),('modules','2')]:
   change('[data-board="C13"][data-field="'+key+'"]',val)
  change('[data-board="C1"][data-field="modules"]','2')
  change('[data-field="generalModules"]','6')
  change('[data-field="capacity"]','8')
  assert 'Faltan 2 módulos' in p.inner_text('#circuit-summary')
  change('[data-field="capacity"]','12')
  assert 'Libres 2' in p.inner_text('#circuit-summary')
  p.context.set_offline(True)
  p.goto('http://127.0.0.1:%s/index.html?prueba=sin-red'%server.server_port)
  assert p.locator('#insbtn').count()==1
  show()
  assert p.input_value('[data-circuit-index="0"]')=='C13'
  assert '1200 W' in p.inner_text('#circuit-summary')
  assert 'Caída 6,4 V' in p.inner_text('#circuit-summary')
  assert 'Demanda 600 W' in p.inner_text('#circuit-summary')
  assert 'Libres 2' in p.inner_text('#circuit-summary')
  assert p.input_value('[data-board="C13"][data-field="id"]')=='2'
  d=p.evaluate("JSON.parse(localStorage['mireforma-v2'])")
  lines=d['list'][d['i']]['rooms'][0]['ins']['c']
  assert lines[0]['to']=='b' and lines[0]['pts']==[[20,20],[20,90],[90,90]],lines
  assert lines[1]['pts']==[[20,20],[20,100],[100,100]]
  assert p.pdf(format='A4').startswith(b'%PDF')
  p.click('#insclose')
  assert not errors,errors
  print(width,'OK')
  p.context.set_offline(False)
  p.evaluate("""()=>{
    const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i];
    const make=(name,px,level,points)=>({...s.rooms[0],name,id:name,px,py:0,level,w:4,l:4,h:2.6,ins:{p:points,c:[]}});
    s.rooms=[make('Inicio',0,0,[{id:'a',t:'cuadro',x:50,y:200,z:160},{id:'p',t:'paso',x:400,y:200},{id:'z',t:'bloqueo',x:200,y:200}]),
    make('Centro',400,0,[{id:'m',t:'subida',x:200,y:200,slab:20}]),
    make('Arriba',400,1,[{id:'b',t:'enc',x:350,y:200,z:30,circuit:'C4'},{id:'c',t:'enc',x:300,y:300,z:30,circuit:'C4'}])];
    s.walls=[];s.cur='Inicio';localStorage['mireforma-v2']=JSON.stringify(d)
  }""")
  show()
  change('[data-branch="1"]','2')
  for key,number in [('C4','1'),('C4.2','2')]:
   change('[data-board="'+key+'"][data-field="id"]',number)
  p.click('#insclose')
  def routes():
   p.locator('#insauto').evaluate('el=>el.click()')
  def rooms():
   return p.evaluate("(()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i].rooms})()")
  routes()
  assert 'Propuesta' in p.inner_text('#insprint'),(p.inner_text('#insprint'),rooms(),errors)
  # El cálculo histórico de 13 m utiliza el camino mixto más corto.
  assert p.input_value('[data-laying="0"]')=='wall'
  p.select_option('[data-laying="0"]','mixed')
  p.click('[data-reject="1"]')
  p.click('#acceptPaths')
  assert 'Aceptada' in p.inner_text('#insprint')
  assert 'Rechazada' in p.inner_text('#insprint')
  def verify():
   rs=rooms()
   lines=[r['ins']['c'] for r in rs]
   assert [len(x) for x in lines]==[1,1,1],lines
   assert len(lines[0][0]['pts'])>=4,lines
   assert abs(lines[2][0]['dz1'])==280,lines
   assert rs[2]['ins']['p'][1]['route']=='off'
  verify()
  p.click('#insclose')
  show()
  assert p.input_value('[data-board="C4.2"][data-field="id"]')=='2'
  assert p.input_value('[data-board="C4"][data-field="id"]')=='1'
  verify()
  p.click('#insclose')
  if width==1600:
   p.locator('#insmodel').evaluate('el=>el.click()')
   print('WebGL',errors,p.locator('#servicePanel').count(),p.inner_text('#hint'))
   p.locator('#serviceWalls').uncheck()
   p.locator('[data-layer="0"]').uncheck()
   p.locator('#serviceFloor').select_option('99')
   assert 'Arriba' in p.inner_text('#servicePick') and 'Inicio' in p.inner_text('#servicePick')
   p.locator('#ghostHome').check()
   p.locator('#serviceCut').fill('240')
   assert '240 cm' in p.inner_text('#cutLabel')
   p.locator('#serviceFloor').select_option('1')
   p.locator('[data-layer="0"]').check()
   pick=p.locator('#servicePick option').filter(has_text='Enchufe (').first.get_attribute('value')
   p.select_option('#servicePick',pick)
   p.fill('#sx3','360')
   p.click('#apply3')
   assert rooms()[2]['ins']['p'][0]['x']==360
   assert rooms()[2]['ins']['c'][0]['pts'][0][0]==360
   p.click('#rclose')
  p.locator('#insdossier').evaluate('el=>el.click()')
  assert 'Cable de enchufes' in p.inner_text('#insprint')
  assert '13 m' in p.locator('#insprint tr').filter(has_text='Cable de enchufes (+10 % de margen)').first.inner_text()
  p.click('#insclose')
  p.evaluate("""()=>{let d=JSON.parse(localStorage['mireforma-v2']);d.list[d.i].rooms[1].ins.p=[];localStorage['mireforma-v2']=JSON.stringify(d)}""")
  p.reload()
  p.click('#insbtn')
  routes()
  assert 'Sin ruta viable' in p.inner_text('#insprint')
  assert all(not r.get('ins',{}).get('c') for r in rooms())
  assert not errors,errors
  print(width,'Rutas OK')
  p.click('#insclose')
  p.evaluate('''()=>{
    let d=JSON.parse(localStorage['mireforma-v2']),r=d.list[d.i].rooms[0];
    r.ins.c=[{id:'uno',k:'fuerza',h:35,pts:[[10,80],[300,80]]},
      {id:'dos',k:'tfria',h:35,pts:[[150,10],[150,170]]},
      {id:'tres',k:'tcal',h:35,pts:[[10,86],[300,86]]},
      {id:'alto',k:'vent',h:235,pts:[[140,10],[140,170]]}];
    localStorage['mireforma-v2']=JSON.stringify(d)
  }''')
  p.reload()
  p.click('#insbtn')
  def review():
   p.locator('#insreview').evaluate('el=>el.click()')
  review()
  info=p.locator('#insprint section').first.inner_text()
  assert 'Posible colisión' in info and 'paralelos' in info and '#alto' not in info,info
  p.click('[data-locate="0"]')
  assert p.locator('#conflict2d').count()==1
  if width==1600:
   review()
   p.click('[data-spatial="0"]')
   assert not p.is_checked('#serviceWalls')
   p.click('#rclose')
  assert not errors,errors
  print(width,'Interferencias OK')

  p.evaluate("""()=>{
    const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
    r.items=[{t:'nevera',x:100,y:100,w:60,d:60,r:0}];r.ins={p:[],c:[]};
    s.rooms=[r];s.cur=r.id;
    localStorage['mireforma-v2']=JSON.stringify(d)
  }""")
  p.reload()
  p.click('#insbtn')
  original=rooms()[0]['ins']['p'][0]
  assert original['t']=='enc' and original['owner']
  p.evaluate("""()=>{let d=JSON.parse(localStorage['mireforma-v2']);d.list[d.i].rooms[0].items[0].x+=60;localStorage['mireforma-v2']=JSON.stringify(d)}""")
  p.reload()
  p.click('#insbtn')
  points=rooms()[0]['ins']['p']
  assert len(points)==1 and points[0]['x']==original['x']+60 and points[0]['id']==original['id'],points
  p.locator('#inslayer > g').first.click(force=True)
  p.locator('#inssel [data-a="del"]').evaluate('el=>el.click()')
  p.reload()
  p.click('#insbtn')
  assert not rooms()[0].get('ins',{}).get('p')
  p.locator('#recoverIns').evaluate('el=>el.click()')
  assert len(rooms()[0]['ins']['p'])==1
  assert not errors,errors
  print(width,'Aparatos OK')
  p.context.close()
server.shutdown()
