"""Prueba de extracción, apertura local sin red e intercambio de proyectos."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json, tempfile, subprocess, sys
root=Path(__file__).resolve().parents[1]
exe=Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    subprocess.run([str(exe),'--comprobar'],cwd=tmp,check=True)
    html=Path(tmp)/'prueba-ver2/index.html'
    assert html.read_text(encoding='utf8')==(root/'index.html').read_text(encoding='utf8')
    browser=pw.chromium.launch()
    def open_page(file):
        page=browser.new_page(viewport={'width':1600,'height':1000})
        page.set_default_timeout(6000)
        page.context.set_offline(True)
        page.goto(file.as_uri())
        page.wait_for_selector('#insbtn')
        return page
    def export(page):
        with page.expect_download() as dl:
            page.locator('#fsave').evaluate('el=>el.click()')
        return json.loads(dl.value.path().read_text(encoding='utf8'))
    old=open_page(Path(sys.argv[2]).resolve() if len(sys.argv)>2 else html)
    project=export(old)
    project['pname']='Proyecto de prueba · Ver-2'
    old.context.close()
    file=Path(tmp)/'vivienda.json'
    file.write_text(json.dumps(project),encoding='utf8')
    new=open_page(html)
    assert 'Ver-2' in new.title()
    errors=[]
    new.on('pageerror',lambda e: errors.append(str(e)))
    new.set_input_files('#ffile',file)
    new.wait_for_function("JSON.parse(localStorage['mireforma-v2']).list.some(p=>p.pname==='Proyecto de prueba · Ver-2')")
    new.reload()
    saved=export(new)
    assert saved['pname']==project['pname']
    for p in (project,saved):
        p['summary']=[(r['name'],r['w'],r['l'],r['h'],[(i['t'],i['x'],i['y']) for i in r['items']]) for r in p['rooms']]
    assert project['summary']==saved['summary']
    new.click('#insbtn')
    new.locator('#inscircuits').evaluate('el=>el.click()')
    assert 'Capacidad del cuadro' in new.inner_text('#insprint')
    assert not errors,errors
    print('Ver-2 sin red, apertura, persistencia, exportación y cuadro correctos.',len(saved['rooms']),'estancias')
    browser.close()
