from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch()
 p=b.new_page(viewport={'width':1600,'height':1000})
 p.set_default_timeout(5000)
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.goto((Path.cwd()/'index.html').as_uri())
 def project():return p.evaluate("(()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i]})()")
 old=project()['rooms'][0]
 p.locator('[data-id="open"]').first.evaluate('e=>e.click()')
 p.click('#divideBtn')
 def draw(x,y,u,v):
    a,b=p.eval_on_selector('#spaceMap','(s,a)=>a.map(([x,y])=>{let p=new DOMPoint(x,y).matrixTransform(s.getScreenCTM());return [p.x,p.y]})',[[x,y],[u,v]])
    p.mouse.move(*a)
    p.mouse.down()
    p.mouse.move(*b,steps=6)
    p.mouse.up()
 draw(0,0,200,220)
 assert p.input_value('#space2')=='200'
 assert not p.is_disabled('#spaceApply'),(errors,p.inner_text('#spaceStatus'))
 with p.expect_download() as dl:p.click('#spaceApply')
 copy=json.loads(dl.value.path().read_text())
 assert len(copy['list'][0]['rooms'][-1]['items'])==0
 def items():return project()['rooms'][-1]['items']
 assert len(items())==3,items()
 assert sum(bool(i.get('door')) for i in items())==1
 p.click('#undo')
 assert len(items())==0
 p.click('#redo')
 assert len(items())==3
 p.click('#divideBtn')
 assert p.is_disabled('#spaceApply')
 p.select_option('#spaceType',label='Pasillo')
 for i,v in enumerate([200,0,110,700]):p.fill('#space'+str(i),str(v))
 p.click('#spaceApply')
 p.reload()
 assert len(items())==4 and items()[-1]['name']=='Pasillo'
 assert len(project()['rooms'][0]['items'])==len(old['items'])
 p.click('#vc')
 p.click('#divideBtn')
 assert p.input_value('#spaceHost')=='-1'
 r=project()['rooms'][-1]
 draw(r['px']+400,r['py']+100,r['px']+650,r['py']+350)
 assert p.input_value('#spaceHost')!='-1'
 p.click('#spaceCancel')
 p.click('#divideBtn')
 p.select_option('#spaceType',label='Habitación')
 p.click('#spaceApply')
 assert project()['rooms'][-1]['name']=='Habitación'
 assert not errors,errors
 print('OK · baño, puerta, tabiques, copia previa, deshacer, rehacer, solapamiento, pasillo, reapertura y habitación independiente')
