from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch()
    p=b.new_page(viewport=dict(width=1600,height=1000))
    p.set_default_timeout(4500)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path.cwd()/'index.html').as_uri())
    def rooms():
        return p.evaluate("()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i].rooms}")
    def add(name):
        p.locator('#catalog').get_by_text(name,exact=True).first.evaluate('e=>e.click()')
        assert not errors,errors
    p.evaluate("""()=>{
      const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
      s.rooms=[0,1,2,3].map(n=>({...r,id:'r'+n,name:'Espacio '+n,level:n,items:[],w:10,l:5,px:0,py:0,ins:{p:[],c:[]}}));
      s.servicesEnabled=false;s.cur='r1';
      s.rooms[0].ins.p=[{id:'cat',t:'rj45',x:10,y:15,z:30}];
      s.rooms[2].items=[{t:'x_router',x:30,y:20,w:24,d:16,r:0}];
      s.rooms[3].ins.p=[{t:'router',x:200,y:200,z:160,id:'ref'}];
      localStorage['mireforma-v2']=JSON.stringify(d)
    }""")
    p.reload()
    def pts(n):return rooms()[n]['ins']['p']
    assert not errors,errors
    assert not any(q.get('sourceHub') for q in pts(2))
    add('Router wifi')
    def network():
        main=next(q for q in pts(1) if q['t']=='router')
        for n in (0,2,3):
            jack=next(q for q in pts(n) if q['t']=='rj45')
            assert jack['sourceHub']==main['hubId']
            if n>1:
                assert sorted(q['t'] for q in pts(n))==['enc','rj45','router']
                assert jack['uplinkFor']==next(q['hubId'] for q in pts(n) if q['t']=='router')
    network()
    add('Lavabo')
    add('Fregadero')
    add('Lavadora')
    add('Mueble TV con televisor')
    add('Nevera americana')
    expected={'lavabo':['caliente','desague','fria'],'fregadero':['caliente','desague','fria'],'lavadora':['desague','enc','fria'],'x_tv_mueble':['enc','rj45'],'x_nevera_americana':['enc'],'x_router':['enc','router']}
    def check():
        r=rooms()[1]
        for i in r['items']:
            points=[q for q in r['ins']['p'] if q.get('owner')==i['serviceKey']]
            assert sorted(q['t'] for q in points)==expected[i['t']],i
            assert len(set((q['x'],q['y']) for q in points))==len(points)
        assert len(r['items'])==6
    check()
    p.reload()
    network()
    check()
    p.click('#insbtn')
    p.locator('#insnet').evaluate('e=>e.click()')
    assert 'Router principal' in p.inner_text('#netEditor')
    assert p.inner_text('#netEditor').count('router secundario')==2
    p.click('#insclose')
    p.evaluate("""()=>{const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i];s.rooms[1].items=s.rooms[1].items.filter(i=>i.t!=='x_router');localStorage['mireforma-v2']=JSON.stringify(d)}""")
    p.reload()
    assert not any(q.get('sourceHub') for r in rooms() for q in r['ins']['p'])
    assert not errors,errors
    print('OK · equipos, agua, electricidad, TV, tres routers, reapertura y retirada del principal')
    b.close()

