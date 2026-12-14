from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch()
    p=b.new_page(viewport=dict(width=1600,height=1000))
    p.set_default_timeout(6000)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path.cwd()/'index.html').as_uri())
    p.evaluate("""()=>{
      const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
      s.envelope={0:{length:1000,width:400,end:50,side:20}};
      s.rooms=[0,1,2].map(k=>({...r,id:'room'+k,items:[],name:'Zona '+k,px:50+300*k,py:20,w:3,l:3.6,level:0}));
      s.rooms[1].items=[{id:'z',t:'zona',x:160,y:0,w:140,d:180,r:0,g:'a',name:'Aseo'},
        {id:'t',t:'tabique',x:150,y:0,w:170,d:10,r:90,g:'a'},
        {id:'u',t:'tabique',x:160,y:170,w:140,d:10,r:0,g:'a',door:true}];
      s.cur='room0';localStorage['mireforma-v2']=JSON.stringify(d)
    }""")
    p.reload()
    p.click('#vc')
    def rooms():
        return p.evaluate("()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i].rooms}")
    def drag(selector,dx):
        x,y,scale=p.eval_on_selector(selector,"e=>{const b=e.getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2,e.getScreenCTM().a]}")
        p.mouse.move(x,y)
        p.mouse.down()
        p.mouse.move(x+dx*scale,y,steps=6)
        p.mouse.up()
    drag('[data-edge="0"]',30)
    a=rooms()
    assert abs(a[1]['px']-380)<=2,a[1]['px']
    assert abs(sum(r['w'] for r in a)-9)<.001
    p.click('#undo')
    assert rooms()[1]['px']==350
    p.fill('#sharedAt','365')
    p.click('#sharedSet')
    assert rooms()[1]['px']==365
    drag('[data-zone="1"]',15)
    assert abs(rooms()[1]['items'][0]['w']-125)<=2,rooms()[1]['items']
    p.reload()
    p.click('#vc')
    assert p.locator('.sharedEdge').count()==3
    assert rooms()[1]['px']==365
    p.click('#editZones')
    p.locator('dialog[open] button').first.click()
    p.fill('#spaceName','Baño')
    p.fill('#space3','150')
    p.select_option('#spaceDoor','2')
    p.locator('#editDoorPos').fill('65')
    p.click('#spaceApply')
    p.reload()
    p.click('#editZones')
    p.locator('dialog[open] button').first.click()
    assert p.input_value('#spaceName')=='Baño'
    assert p.input_value('#space3')=='150'
    assert p.input_value('#editDoorPos')=='65'
    assert not errors,errors
    print('OK · muro común, tabique de baño, perímetro, edición exacta, deshacer y reapertura')
    b.close()

