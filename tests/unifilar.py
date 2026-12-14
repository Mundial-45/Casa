from pathlib import Path
from playwright.sync_api import sync_playwright
from xml.etree import ElementTree as ET
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    p=browser.new_page(viewport={'width':1500,'height':1000})
    p.set_default_timeout(5000)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path.cwd()/'index.html').as_uri())
    p.evaluate("""()=>{
      const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
      r.items=[];s.rooms=[r];s.cur=r.id;r.w=5;r.l=4;
      r.ins={p:[{id:'a',t:'cuadro',panelId:'principal',x:10,y:20,z:140},
        {id:'b',t:'subcuadro',panelId:'secundario',x:150,y:20,z:150,circuit:'C2'},
        {id:'c',t:'enc',x:320,y:120,z:30,circuit:'C3',watts:900,route:'on'},
        {id:'d',t:'enc',x:420,y:120,z:30,circuit:'C4',watts:300,route:'on'}],c:[]};
      s.board={C3:{phases:1,volts:230,amp:10,section:2.5,id:1},C4:{phases:3,id:1}};
      localStorage['mireforma-v2']=JSON.stringify(d)
    }""")
    def show():
        p.reload()
        p.click('#insbtn')
        p.locator('#inscircuits').evaluate('el=>el.click()')
    def data():
        return p.evaluate("(()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i]})()")
    def select(k,f,v):
        p.select_option('[data-board="'+k+'"][data-field="'+f+'"]',v)
    show()
    select('C2','panel','principal')
    select('C3','panel','secundario')
    select('C4','panel','principal')
    select('C3','phase','2')
    alias=p.locator('[data-board="C3"][data-field="alias"]')
    alias.fill('Cocina & horno')
    alias.press('Tab')
    select('general','parts','1')
    def verify():
        assert data()['board']['C3']['alias']=='Cocina & horno'
        assert data()['board']['C3']['phase']==2
        lines=data()['rooms'][0]['ins']['c']
        assert {l['to']:l['from'] for l in lines}=={'c':'b','d':'a'},lines
        text=p.inner_text('#circuit-summary')
        assert '1000 W' in text and 'PIA distinto' in text and 'Sección inferior' in text,text
        assert p.locator('.schemePage').count()==2
    verify()
    show()
    verify()
    with p.expect_download() as dl:
        p.locator('[data-save-diagram]').first.click()
    xml=ET.parse(dl.value.path())
    assert 'Cocina & horno' in ''.join(xml.getroot().itertext())
    assert p.pdf(format='A4').startswith(b'%PDF')
    p.click('#insclose')
    p.locator('#insdossier').evaluate('el=>el.click()')
    detail=p.inner_text('#insprint')
    assert detail.count('Diferencial ID 1')==2 and 'PIA C3' in detail
    p.click('#insclose')
    p.locator('#inscircuits').evaluate('el=>el.click()')
    select('C3','panel','principal')
    assert all(l['from']=='a' for l in data()['rooms'][0]['ins']['c'])
    select('C3','panel','secundario')
    p.evaluate("""()=>{let d=JSON.parse(localStorage['mireforma-v2']),r=d.list[d.i].rooms[0];r.ins.p=r.ins.p.filter(q=>q.id!=='b');localStorage['mireforma-v2']=JSON.stringify(d)}""")
    show()
    assert 'Cuadro eliminado' in p.inner_text('#circuit-summary')
    assert not any(l['to']=='c' for l in data()['rooms'][0]['ins']['c'])
    assert not errors,errors
    print('OK · cuadros, fases, reasignación, avisos, persistencia, SVG, PDF y retirada de origen')
    browser.close()
