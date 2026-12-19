from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch()
 for width in [1400,390]:
  p=b.new_page(viewport=dict(width=width,height=1000),has_touch=width==390)
  p.set_default_timeout(6000)
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.context.set_offline(True)
  p.goto((Path.cwd()/'index.html').as_uri())
  p.evaluate("""()=>{
    const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
    s.rooms=[r];s.cur=r.id;r.name='Cocina';r.w=5;r.l=3.5;r.h=2.6;r.roof='plano';r.px=r.py=r.level=0;s.walls=[];r.items=[{t:'ventana',x:200,y:0,w:110,d:12,r:0,hz:120},{t:'puerta',x:300,y:338,w:90,d:12,r:0,hz:210}];
    const a=[['cuadro',0,50,160],['enc2',140,0,110],['enc',150,0,110],['int',160,0,110],['techo',250,175,260],['aplique',500,230,200],['enc',0,270,30],['enc2',500,90,110],['entrada',0,300,50],['fria',120,0,50],['caliente',128,0,50],['fria',500,80,50],['caldera',0,180,120],['desague',125,0,20],['desague',500,120,20],['bajante',0,220,10],['router',0,120,130],['rj45',480,350,30],['rj45',125,0,110]];
    const lines=[['fuerza',[[0,50],[0,0],[150,0]]],['luz',[[0,50],[250,50],[250,175]]],['fuerza',[[0,50],[0,270]]],['fuerza',[[0,50],[0,0],[500,0],[500,90]]],['luz',[[250,175],[500,175],[500,230]]],['tfria',[[0,300],[0,0],[120,0]]],['tcal',[[0,180],[0,0],[128,0]]],['tfria',[[0,300],[0,350],[500,350],[500,80]]],['tdes',[[125,0],[0,0],[0,220]]],['tdes',[[500,120],[500,350],[0,350],[0,220]]],['red',[[0,120],[0,350],[480,350]]],['red6a',[[0,120],[0,0],[125,0]]]];
    r.ins={p:a.map(([t,x,y,z],i)=>({id:'p'+i,t,x,y,z,circuit:t.startsWith('enc')?'C2':undefined})),c:lines.map(([k,pts],i)=>({k,pts,id:'l'+i,h:k==='luz'?260:k==='tdes'?15:50}))};
    localStorage['mireforma-v2']=JSON.stringify(d)
  }""")
  def click(i):
   p.locator(i).first.evaluate('e=>e.click()')
   assert not errors,errors
  p.reload()
  click('#insbtn');click('#viewSheets')
  for key in ['E','R','A','D']:
   click('[data-sheet="'+key+'"]')
   if len(sys.argv)>1 and (width==1400 or key=='A'):
    p.locator('#clearPlans').screenshot(path=str(Path(sys.argv[1])/f'{key}{width}.png'))
   assert p.locator('#mapPreview svg polyline').count()==dict(E=5,R=2,A=3,D=2)[key]
   assert p.locator('#mapPreview tbody tr[data-mark]').count()==dict(E=9,R=3,A=5,D=3)[key]
   click('#mapPreview tbody tr[data-trace="0"]')
   assert p.locator('#mapPreview polyline.sheetChosen').count()==1
   click('#mapLarger')
   assert p.inner_text('#mapFit')==('150 %' if width>650 else '250 %')
   click('#mapReset')
   assert not p.locator('#mapPreview .sheetMuted').count()
  click('#mapBook')
  assert p.locator('#insprint svg.sheetView').count()==4
  if len(sys.argv)>1:p.pdf(path=str(Path(sys.argv[1])/f'{width}.pdf'),format='A4',print_background=True)
  click('#backMaps');click('#insclose')
  assert not errors,errors
  print(width,'OK cuatro sistemas, referencias, zoom e impresión')
  p.close()
 b.close()
