from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch()
    p=b.new_page(viewport=dict(width=1536,height=850))
    p.set_default_timeout(5000)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path.cwd()/'index.html').as_uri())
    p.evaluate("""()=>{
      const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
      s.rooms=[0,1,1].map((level,i)=>({...r,id:'room'+i,name:'Zona '+i,level,px:i===2?400:0,py:0,w:4,l:3,items:[],ins:{p:[],c:[]}}));
      s.cur='room0';
      s.rooms[2].ins.p=[{id:'a',t:'enc',x:200,y:40,z:30},{id:'b',t:'techo',x:180,y:110,z:250}];
      localStorage['mireforma-v2']=JSON.stringify(d)
    }""")
    p.reload()
    p.click('#insbtn')
    def state():return p.evaluate("localStorage['mireforma-v2']")
    old=state()
    p.click('#wireButton')
    assert 'Cuadro provisional' in p.inner_text('.wireOverview')
    assert p.locator('.wireFloor').count()==2
    assert p.locator('.wireDraft').count()==6
    assert 'Sin recorrido viable' not in p.inner_text('.wireOverview')
    p.click('#insclose')
    assert state()==old
    p.evaluate("""()=>{
      const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i];
      s.rooms[0].ins={p:[],c:[]};s.rooms[0].ins.p=[{id:'origin',t:'cuadro',x:70,y:20,z:160}];
      s.rooms[2].ins.c=[{id:'cable',k:'fuerza',pts:[[200,40],[70,40]],h:30}];
      localStorage['mireforma-v2']=JSON.stringify(d)
    }""")
    p.reload()
    p.click('#vc')
    p.click('#planMenuToggle')
    p.click('#quickElectric')
    assert 'Cuadro provisional' not in p.inner_text('.wireOverview')
    assert p.locator('.wireSaved').count()==1
    assert p.locator('.wireDraft').count()==3
    assert not errors,errors
    print('OK · cables, paso, subida, cuadro real y provisional, línea manual, sin cambios al previsualizar')
    b.close()

