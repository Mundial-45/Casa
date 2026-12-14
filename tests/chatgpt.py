from pathlib import Path
from playwright.sync_api import sync_playwright
import json

with sync_playwright() as pw:
    browser=pw.chromium.launch()
    p=browser.new_page(viewport=dict(width=1600,height=950))
    errors=[]
    calls=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.on('request',lambda r:calls.append(r.url) if r.url.startswith('http') else None)
    p.set_default_timeout(4000)
    p.goto((Path.cwd()/'index.html').as_uri())
    p.evaluate("localStorage.setItem('mireforma-ia-key','gemini-secret')")
    p.locator('[data-id="open"]').first.evaluate('e=>e.click()')
    p.click('#gptButton')
    assert not p.locator('#gptPanel input[type=password]').count()
    p.fill('#gptInput','Baño')
    p.click('#gptCopy')
    assert p.text_content('#gptData')=='Baño'
    p.check('#gptInclude')
    p.click('#gptCopy')
    data=p.text_content('#gptData')
    assert 'gemini-secret' not in data
    n=json.loads(data.splitlines()[-1])['actual']
    p.click('#gptImport summary')
    p.fill('#gptReply','{}')
    p.click('#gptParse')
    assert not p.is_visible('#gptReview')
    p.fill('#gptReply',json.dumps(dict(tipo='estancia',nombre='Baño',n=n,x=0,y=0,ancho=200,fondo=150)))
    p.click('#gptParse')
    p.click('#gptReview')
    assert p.input_value('#spaceName')=='Baño'
    p.click('#spaceCancel')
    p.click('#iabtn')
    assert p.is_visible('#ia')
    assert p.evaluate("localStorage.getItem('mireforma-ia-key')")=='gemini-secret'
    assert not calls,calls
    assert not errors,errors
    print('OK sin API, sin red, propuesta manual y Gemini independiente')
    browser.close()

