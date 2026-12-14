from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch()
    p=b.new_page(viewport=dict(width=1600,height=950))
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.set_default_timeout(4000)
    p.goto((Path.cwd()/'index.html').as_uri())
    p.locator('[data-id="open"]').first.evaluate('e=>e.click()')
    def walls():
        return p.evaluate("""()=>{const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i];return s.rooms.find(r=>r.id===s.cur).items.filter(i=>i.t==='tabique')}""")
    p.click('#insidePlan')
    p.select_option('#iwAxis','v')
    p.fill('#iwLen','200')
    p.fill('#iwHeight','210')
    p.fill('#iwThick','18')
    p.fill('#iwY','100')
    p.fill('#iwX','9999')
    p.click('#iwAdd')
    assert not walls() and p.text_content('#iwError')
    p.fill('#iwX','50')
    p.click('#iwAdd')
    def check():
        i=walls()[0]
        assert [i[k] for k in ('x','y','w','d','hz','r')]==[50,100,200,18,210,90],i
    check()
    p.click('#undo')
    assert not walls()
    p.click('#redo')
    check()
    p.click('#vc')
    p.click('#insideHouse')
    p.fill('#iwThick','14')
    p.fill('#iwHeight','190')
    p.click('#iwDraw')
    a,bp=p.eval_on_selector('#plan','s=>[100,300].map(x=>{let p=new DOMPoint(x,150).matrixTransform(s.getScreenCTM());return [p.x,p.y]})')
    p.mouse.move(*a)
    p.mouse.down()
    p.mouse.move(*bp,steps=6)
    p.mouse.up()
    p.wait_for_timeout(500)
    p.reload()
    check()
    i=walls()[1]
    assert i['d']==14 and i['hz']==190 and i['r']==0,i
    assert not errors,errors
    print('OK muro interior')
    b.close()

