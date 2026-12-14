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
    browser.close()
