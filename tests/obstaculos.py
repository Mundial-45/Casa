from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch()
    page=b.new_page(viewport={'width':1500,'height':1000})
    page.set_default_timeout(6000)
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto((Path.cwd()/'index.html').as_uri())
    page.evaluate("""()=>{
      const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
      s.rooms=[r];s.cur=r.id;r.w=5;r.l=4;r.h=2.6;r.roof='plano';r.px=0;r.py=0;r.level=0;s.walls=[];
      r.items=[{t:'nevera',x:200,y:140,w:80,d:90,r:0,hz:170,name:'Frigorífico de prueba',declined:['enc']}];
      r.ins={p:[{id:'a',t:'cuadro',x:40,y:180,z:140},{id:'b',t:'enc',x:460,y:180,z:30,route:'on'}],
      c:[{id:'alto',k:'red',h:235,pts:[[20,185],[480,185]]}]};
      localStorage['mireforma-v2']=JSON.stringify(d)
    }""")
    def click(id):
        page.locator('#'+id).evaluate('el=>el.click()')
    def room():
        return page.evaluate("(()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i].rooms[0]})()")
    def auto():
        return next(l for l in room()['ins']['c'] if l.get('managed'))
    def check():
        page.reload()
        click('insbtn')
        click('insreview')
        return page.locator('#insprint section').first.inner_text()
    report=check()
    assert 'Frigorífico de prueba' in report and '#alto' not in report,report
    page.locator('[data-locate]').first.click()
    assert page.locator('#conflict2d').count()==1
    click('insreview')
    page.locator('[data-spatial]').first.click()
    assert page.locator('#servicePanel').count()==1
    click('rclose')
    click('insreview')
    page.locator('[data-avoid]').first.click()
    assert 'Desvío aplicado' in page.inner_text('#avoidResult'),page.inner_text('#insprint')
    assert len(auto()['pts'])>=4
    before=auto()['pts']
    assert 'Frigorífico de prueba' not in check()
    assert before==auto()['pts']
    click('resetAvoid')
    assert len(auto()['pts'])==2
    click('insclose')
    click('inscalc')
    el=page.locator('[data-key="ceilingDrop"]')
    el.fill('25')
    el.press('Tab')
    assert 'Falso techo' in check()
    page.evaluate("""()=>{const d=JSON.parse(localStorage['mireforma-v2']),r=d.list[d.i].rooms[0];r.items[0].y=0;r.items[0].d=400;localStorage['mireforma-v2']=JSON.stringify(d)}""")
    check()
    before=auto()['pts']
    page.locator('[data-avoid]').first.click()
    assert 'Se conserva' in page.inner_text('#avoidResult')
    assert auto()['pts']==before
    page.evaluate("""()=>{const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];r.items=[];r.ins.c=[{id:'bajo',k:'tfria',h:35,pts:[[20,185],[480,185]]},{id:'alto',k:'red',h:130,pts:[[20,185],[480,185]]}];s.walls=[{id:'muro',x:200,y:0,t:12,len:400,h:250,v:true,level:0,ops:[{t:'ventana',pos:120,w:110}]}];localStorage['mireforma-v2']=JSON.stringify(d)}""")
    report=check()
    assert 'Paso por hueco' in report and 'Muro independiente' in report,report
    assert not room()['items']
    page.evaluate('''()=>{const d=JSON.parse(localStorage['mireforma-v2']),r=d.list[d.i].rooms[0];r.ins.p.push({...r.ins.p[1],id:'otro',routeId:undefined});r.ins.c.push({...r.ins.c[0],id:'copia',pts:[...r.ins.c[0].pts].reverse()});localStorage['mireforma-v2']=JSON.stringify(d)}''')
    check()
    text=page.inner_text('#insprint')
    assert all(v in text for v in ['Punto duplicado','Ruta interrumpida','Trazados coincidentes','Extremo libre']),text
    page.locator('[data-issue]').first.click()
    assert page.locator('#conflict2d').count()==1
    assert not page.locator('button',has_text='Descargar datos anteriores').count()
    page.evaluate("localStorage['mireforma-v2']='{roto'")
    page.reload()
    with page.expect_download() as dl:
        page.get_by_text('Descargar datos anteriores',exact=True).click()
    assert dl.value.path().read_text()=='{roto'
    assert not errors,errors
    print('OK · volumen, altura, plano, 3D, desvío, persistencia, bloqueo total, falso techo y ventanal')
    b.close()
