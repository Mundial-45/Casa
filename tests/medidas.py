from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch()
    p=b.new_page(viewport=dict(width=1600,height=950))
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.on('request',lambda r:errors.append(r.url) if r.url.startswith('http') else None)
    p.set_default_timeout(3000)
    p.goto((Path.cwd()/'index.html').as_uri())
    p.evaluate("""()=>{
      const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
      s.rooms=[r];s.cur=r.id;
      Object.assign(r,{w:5,l:5,px:0,py:0,items:[{t:'tabique',id:'w1',x:50,y:50,w:200,d:10,r:0},{t:'puerta',id:'p1',x:488,y:200,w:90,d:12,r:90}]});
      localStorage['mireforma-v2']=JSON.stringify(d)
    }""")
    p.reload()
    def room():
        return p.evaluate("()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i].rooms[0]}")
    def ask(text,target='-1',ok=True):
        if not p.is_visible('#gptPanel'):p.click('#gptButton')
        p.select_option('#gptTarget',target)
        p.fill('#gptInput',text)
        p.click('#gptTry')
        assert p.is_visible('#gptApply')==ok,(text,p.text_content('#gptResult'),errors)
    ask('Cambia la habitación a 3,5 × 4 m')
    assert room()['w']==5
    p.click('#gptApply')
    assert room()['w']==3.5 and room()['l']==4
    assert room()['items'][1]['x']==338
    p.click('#undo')
    assert room()['w']==5
    ask('1 x 2 m',ok=False)
    ask('Mueve 20 cm a la derecha','0')
    p.click('#gptApply')
    assert room()['items'][0]['x']==70
    ask('grosor 150 mm','0')
    p.click('#gptApply')
    assert room()['items'][0]['d']==15
    ask('Añade baño de 2 x 1,5 m')
    p.click('#gptApply')
    assert p.input_value('#space2')=='200' and p.input_value('#space3')=='150'
    p.click('#spaceCancel')
    ask('Añade muro de 2 m x 10 cm')
    p.click('#gptApply')
    assert p.input_value('#iwLen')=='200' and p.input_value('#iwThick')=='10'
    p.click('#iwClose')
    p.locator('[data-id="attic"]').first.evaluate('e=>e.click()')
    ask('Laterales 80 cm y 110 cm, cumbrera 3,5 m')
    p.click('#gptApply')
    assert [float(p.input_value('#'+k)) for k in ('h2','h3','h')]==[.8,1.1,3.5]
    assert not errors,errors
    b.close()
    print('OK medidas, límites, deshacer, mover, muro, baño y ático sin red')

