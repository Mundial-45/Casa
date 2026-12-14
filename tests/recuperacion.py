from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    p=browser.new_page()
    p.goto((Path.cwd()/'index.html').as_uri())
    raw=p.evaluate("""()=>{
      const key='mireforma-v2',one=JSON.parse(localStorage[key]).list[0],two=JSON.parse(JSON.stringify(one));
      one.pname='Casa';two.pname='Casa';
      for(const [project,id,x] of [[one,'uno',35],[two,'dos',60]]){
        project.rooms[0].ins={p:[{id,t:'enc',x,y:50,z:30}],c:[]}
      }
      return localStorage[key]=JSON.stringify({list:[one,null,two],i:2});
    }""")
    p.reload()
    def state():return p.evaluate("JSON.parse(localStorage['mireforma-v2'])")
    for n in range(2):
        d=state()
        assert len(d['list'])==2 and d['i']==1
        assert [x['rooms'][0]['ins']['p'][0]['id'] for x in d['list']]==['uno','dos']
        with p.expect_download() as dl:p.get_by_text('Descargar datos anteriores',exact=True).click()
        assert dl.value.path().read_text()==raw
        p.reload()
    p.get_by_text('Cerrar aviso',exact=True).click()
    p.reload()
    assert p.get_by_text('Cerrar aviso',exact=True).count()==0
    print('OK · recuperación selectiva, proyecto activo, instalaciones, copia íntegra y reapertura')
    with p.expect_download() as collection:
        p.locator('#libraryBackup').evaluate('el=>el.click()')
    backup=collection.value.path()
    assert len(json.loads(backup.read_text())['list'])==2
    p.set_input_files('#ffile',dict(name='biblioteca.json',mimeType='application/json',buffer=backup.read_bytes()))
    p.click('#cancelRestore')
    assert len(state()['list'])==2
    p.set_input_files('#ffile',dict(name='recuperacion.json',mimeType='application/json',buffer=raw.encode()))
    assert p.locator('dialog .entries input').count()==2
    p.locator('dialog .entries input').last.check()
    p.click('#restoreSelected')
    p.reload()
    d=state()
    assert len(d['list'])==3 and d['i']==2
    assert d['list'][2]['pname']=='Casa (copia 1)'
    assert d['list'][2]['rooms'][0]['ins']['p'][0]['id']=='dos'
    print('OK · biblioteca, cancelación, restauración selectiva y nombres repetidos')
    browser.close()
