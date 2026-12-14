from pathlib import Path
from playwright.sync_api import sync_playwright
import json

with sync_playwright() as pw:
    browser=pw.chromium.launch()
    p=browser.new_page(viewport=dict(width=1600,height=950))
    errors=[]
    calls=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.set_default_timeout(4000)
    key='sk-test-only-000000000'
    def fake(route):
        req=route.request
        assert req.headers['authorization']=='Bearer '+key
        data=req.post_data_json
        calls.append(data)
        assert not data['store'] and 'gemini-secret' not in req.post_data
        if len(calls)==1:
            route.fulfill(status=401,json={})
            return
        q=dict(tipo='muro' if len(calls)==3 else 'estancia',n=len(json.loads(data['input'][-1]['content'])['plano']['espacios'])-1 if len(calls)>2 else 0,nombre='Baño',x=0,y=0,ancho=200,fondo=10 if len(calls)==3 else 150)
        msg=json.dumps(dict(respuesta='Propuesta <b>prueba</b>',propuesta=q))
        route.fulfill(json={'output':[{'content':[{'type':'output_text','text':msg}]}]})
    p.route('https://api.openai.com/**',fake)
    p.goto((Path.cwd()/'index.html').as_uri())
    p.evaluate("localStorage.setItem('mireforma-ia-key','gemini-secret')")
    p.locator('[data-id="open"]').first.evaluate('e=>e.click()')
    p.click('#gptButton')
    p.fill('#gptSecret',key)
    p.click('#gptUse')
    p.fill('#gptInput','Consulta')
    p.click('#gptSend')
    p.wait_for_function("document.querySelector('#gptStatus').textContent.includes('no válida')")
    p.click('#gptSend')
    p.wait_for_selector('#gptLog p')
    assert not p.locator('#gptLog b').count()
    assert not p.is_visible('#gptReview')
    assert json.loads(calls[-1]['input'][-1]['content'])['plano'] is None
    p.check('#gptInclude')
    def items():
        return p.evaluate("()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i].rooms.at(-1).items}")
    before=items()
    p.fill('#gptInput','Muro')
    p.click('#gptSend')
    p.click('#gptReview')
    assert len(calls[-1]['input'])==3
    assert p.input_value('#iwLen')=='200'
    p.click('#iwClose')
    assert items()==before
    p.click('#gptButton')
    p.fill('#gptInput','Baño')
    p.click('#gptSend')
    p.click('#gptReview')
    assert items()==before
    p.click('#spaceApply')
    assert any(i.get('name')=='Baño' for i in items())
    p.click('#undo')
    assert items()==before
    assert key not in p.evaluate("JSON.stringify(localStorage)")
    p.click('#iabtn')
    assert p.is_visible('#ia')
    p.click('#iaclose')
    assert p.evaluate("localStorage.getItem('mireforma-ia-key')")=='gemini-secret'
    p.reload()
    p.set_viewport_size(dict(width=390,height=844))
    p.click('#gptButton')
    assert p.is_visible('#gptSecret') and not p.input_value('#gptSecret')
    assert not errors,errors
    print('OK ChatGPT simulado, privacidad, Gemini, propuestas, cancelación y deshacer')
    browser.close()

