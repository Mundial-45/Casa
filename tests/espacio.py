from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch()
    page=browser.new_page(viewport=dict(width=1536,height=790))
    page.set_default_timeout(5000)
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto((Path.cwd()/'index.html').as_uri())
    page.evaluate("""()=>{
      const db=JSON.parse(localStorage['mireforma-v2']),s=db.list[db.i],r=s.rooms[0];
      s.rooms=Array.from({length:10},(_,i)=>({...r,name:'Habitación '+i,id:'room'+i,level:0,px:i*400,py:0,w:4,l:3,items:[],ins:{p:[],c:[]}}));
      s.cur='room0';
      s.rooms[0].items=[{t:'lavabo',x:10,y:10,w:70,d:50,r:0},{t:'tvpared',x:110,y:10,w:90,d:15,r:0}];
      localStorage['mireforma-v2']=JSON.stringify(db)
    }""")
    page.reload()
    page.click('#vc')
    for w,h in [(1536,790),(1366,700),(1024,680),(390,844)]:
        page.set_viewport_size(dict(width=w,height=h))
        stage=page.locator('#stage').bounding_box()
        assert stage['height']>=h*.55 and stage['y']<h*.33,stage
        page.click('#widePlan')
        assert page.locator('#stage').bounding_box()['width']>=w*.98
        page.click('#widePlan')
    page.set_viewport_size(dict(width=1536,height=790))
    page.click('#projectMenuToggle')
    assert page.is_visible('#fsave')
    page.keyboard.press('Escape')
    page.click('#houseMenuToggle')
    assert page.is_visible('#cwall')
    page.keyboard.press('Escape')
    for name in ['Electric','Water','All','Data']:
        page.click('#vc')
        page.click('#planMenuToggle')
        page.click('#quick'+name)
        assert page.is_visible('#insprint')
        if name in ['Electric','Water']:
            assert page.locator('#insprint svg.insplano circle').count()>0
        page.click('#insclose')
    page.select_option('#serviceGroup','2')
    assert page.is_visible('[data-m=fria]')
    assert not errors,errors
    browser.close()
    print('OK · espacio, menús y planos de instalaciones')

