from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch()
 p=b.new_page(viewport=dict(width=390,height=920),has_touch=True)
 p.set_default_timeout(6000)
 p.context.set_offline(True)
 p.goto((Path.cwd()/'index.html').as_uri())
 p.evaluate("""()=>{
 const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
 s.rooms=[r];s.cur=r.id;r.w=5;r.l=4;r.h=2.6;r.roof='plano';r.px=r.py=r.level=0;s.walls=[];r.items=[];
 s.board={C2:{id:1,amp:16,section:2.5,phases:1}};
 s.installWaste=10;
 r.ins={p:[{id:'p',t:'cuadro',x:0,y:0,z:140},{id:'a',t:'enc',x:300,y:0,z:30,circuit:'C2',route:'on',laying:'wall'},
 {id:'b',t:'enc',x:500,y:0,z:30,circuit:'C2'}],c:[]};
 localStorage['mireforma-v2']=JSON.stringify(d)
 }""")
 p.reload()
 for i in ['insbtn','runSheet']:p.locator('#'+i).evaluate('e=>e.click()')
 report=p.inner_text('#runSummary')
 for role in ['Fase','Neutro','Protección PE','Conducción']:
  row=p.locator('#runSummary table').first.locator('tr').filter(has_text=role).first.inner_text()
  assert '4,10 m' in row and '4,51 m' in row,row
 assert '12,30 m en total' in report and 'Ø exterior 20 mm' in report and 'Propuesta' in report,report
 print('3,00 m horizontales + 1,10 m verticales. Tres conductores de 4,10 m. Margen del 10 %, 4,51 m cada uno. Propuesta excluida.')
 b.close()
