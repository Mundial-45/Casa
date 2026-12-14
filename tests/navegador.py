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
  p.context.set_offline(True)
  show()
  assert p.input_value('[data-circuit-index="0"]')=='C13'
  assert '1200 W' in p.inner_text('#circuit-summary')
  assert p.input_value('[data-board="C13"][data-field="id"]')=='2'
  d=p.evaluate("JSON.parse(localStorage['mireforma-v2'])")
  lines=d['list'][d['i']]['rooms'][0]['ins']['c']
  assert lines[0]['to']=='b' and lines[0]['pts']==[[20,20],[20,90],[90,90]],lines
  assert lines[1]['pts']==[[20,20],[20,100],[100,100]]
  assert p.pdf(format='A4').startswith(b'%PDF')
  p.click('#insclose')
  assert not errors,errors
  print(width,'OK')
  p.context.close()
server.shutdown()

