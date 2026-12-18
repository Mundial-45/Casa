from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch()
 p=b.new_page(viewport=dict(width=1600,height=980))
 p.set_default_timeout(6500)
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.context.set_offline(True)
 p.goto((Path.cwd()/'index.html').as_uri())
 def click(i):p.locator('#'+i).evaluate('e=>e.click()')
 def state():return p.evaluate("()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i].rooms[0].ins}")
 def setup(code):
  p.evaluate("""()=>{const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];"""+code+""";localStorage['mireforma-v2']=JSON.stringify(d)}""")
  p.reload()
  click('insbtn')
 setup("""
 s.rooms=[r];s.cur=r.id;r.w=5;r.l=4;r.h=2.6;r.roof='plano';r.px=r.py=r.level=0;s.walls=[];
 s.board={C2:{id:2,amp:16,section:2.5,phases:1}};
 r.items=['x_monitor','x_consola','lavadora','lavavajillas'].map((t,i)=>({t,x:[80,130,300,350][i],y:0,w:40,d:30,r:0,hz:40}));
 r.ins={p:[{id:'a',t:'cuadro',x:0,y:0,z:140},{id:'u',t:'fria',x:200,y:400,z:50},{id:'e',t:'entrada',x:0,y:400,z:50},{id:'sw',t:'switchred',x:0,y:200,z:120,hubId:'sw'},{id:'n',t:'rj45',sourceHub:'sw',x:0,y:350,z:30}],c:[]}
 """)
 def plugs():return [q for q in state()['p'] if q['t'] in ['enc','enc2']]
 assert [q['t'] for q in plugs()]==['enc2','enc','enc'],(plugs(),errors)
 first=plugs()[0]
 assert first['partner'] and first['y']==0
 click('allRuns3')
 assert p.is_checked('#ghostHome'),errors
 assert 'Propuesta' in p.inner_text('#servicePick')
 for name in ['Electricidad','RJ45','Tuberías','Todo']:
  p.locator('#runFilters button').get_by_text(name,exact=True).click()
  assert p.locator('[data-layer]:checked').count()>=1,name
 option=p.locator('#servicePick option').filter(has_text='Propuesta').first.get_attribute('value')
 p.select_option('#servicePick',option)
 assert 'cm' in p.inner_text('.runSteps')
 click('rclose')
 assert not state()['c']
 click('insauto');click('acceptPaths');click('insclose')
 click('inscircuits')
 for f,txt in [('wireSpec','Cu proyecto X'),('ductSpec','Tubo de prueba')]:
  sel='[data-board="C2"][data-field="'+f+'"]'
  p.fill(sel,txt);p.press(sel,'Tab')
 click('insclose')
 p.reload();click('insbtn')
 click('runSheet')
 report=p.inner_text('#runSummary')
 for word in ['Cu proyecto X','Tubo de prueba','Tomas dobles','PIA 16 A','2,5','Protección PE','Cat 6','agua fría']:
  assert word in report.replace('2.5','2,5'),(word,report[:500],errors)
 assert p.pdf().startswith(b'%PDF')
 click('insclose')
 p.reload();click('insbtn')
 assert plugs()[0]['id']==first['id'] and plugs()[0]['partner']==first['partner']
 setup("r.items[1].x=240")
 assert len(plugs())==4 and not any(q['t']=='enc2' for q in plugs()),plugs()
 assert not errors,errors
 print('OK · pareja, separación, dedicados, rutas 3D, filtros, cuadro, mediciones y PDF')
 b.close()
