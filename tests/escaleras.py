from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch()
    p=b.new_page(viewport=dict(width=1600,height=950))
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.set_default_timeout(4500)
    url=(Path.cwd()/'index.html').as_uri()
    p.goto(url)
    p.evaluate("""()=>{
      const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
      s.rooms=[0,1,2].map(n=>({...r,id:'room'+n,level:n,px:n?50:100,py:n?30:80,w:7,l:6,items:[]}));
      s.rooms[0].items.push({id:'st',t:'escalera',x:20,y:60,w:90,d:300,r:90,hz:280});
      s.cur='room1';
      localStorage['mireforma-v2']=JSON.stringify(d);
    }""")
    p.reload()
    source=Path('index.html').read_text(encoding='utf8')
    cut=source[source.index('function cutGround'):source.index('function arrivalMeshes')]
    area=p.evaluate('()=>{'+cut+'''
        return cutGround([[0,0,7,6]],[{x:70,y:110,w:300,d:90}])
          .reduce((sum,[a,b,c,d])=>sum+(c-a)*(d-b),0)
    }''')
    assert abs(area-39.3)<1e-6
    assert p.locator('#plan .arrival polygon').count()>5
    assert p.get_attribute('#plan .arrival','transform')=='translate(50 50)'
    assert p.get_attribute('#plan .arrival rect','width')=='300'
    p.click('#v3')
    p.click('#vc')
    for n in ('1','2','0','1'):
        p.select_option('#clvl',n)
        assert p.locator('#casa .arrival').count()==int(n=='1'),n
    p.click('#house3d')
    p.wait_for_timeout(500)
    assert not errors,errors
    assert p.locator('#real canvas').count()
    assert p.evaluate("""()=>{const d=JSON.parse(localStorage['mireforma-v2']);return d.list[d.i].rooms.map(r=>r.items.length)}""")==[1,0,0]
    for shape in ('escalera_l','escalera_u','x_escalera_caracol',None):
        p.evaluate('''t=>{
          const d=JSON.parse(localStorage['mireforma-v2']),a=d.list[d.i].rooms[0];
          if(t)Object.assign(a.items[0],{t,w:180,d:220,r:0,x:45,st:null});
          else a.items=[];
          localStorage['mireforma-v2']=JSON.stringify(d);
        }''',shape)
        p.reload()
        p.click('#v2')
        assert p.locator('#plan .arrival').count()==int(bool(shape)),shape
        if shape:assert p.get_attribute('#plan .arrival rect','x')=='45'
        assert not errors,errors
    # Tres escaleras alineadas con distintos orígenes de habitación.
    for n,offset in [(1,0),(2,0),(1,100),(2,100)]:
        p.evaluate("""([n,offset])=>{
          const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i];
          s.rooms.forEach((r,k)=>{
            r.items=[{id:'step'+k,t:'escalera',x:120-r.px+(n===k?offset:0),y:140-r.py,w:90,d:300,r:90,hz:280}];
          });
          s.cur=s.rooms[n].id;
          localStorage['mireforma-v2']=JSON.stringify(d);
        }""",[n,offset])
        p.reload()
        p.click('#v2')
        for panel in ('#plan','#casa'):
            if panel=='#casa':
                p.click('#vc')
                p.select_option('#clvl',str(n))
            assert p.locator(panel+' .it').count()>=1
            assert p.locator(panel+' .arrival').count()==int(bool(offset)),(panel,n,offset)
            if offset:
                marker=p.locator(panel+' .partial rect')
                assert abs(float(marker.get_attribute('width'))-98)<.01
                assert not p.locator(panel+' .arrival polygon').count()
        p.click('#house3d')
        p.wait_for_timeout(250)
        assert not errors,errors


    b.close()
    print('OK llegada 2D y 3D, giro, tres plantas y sin duplicados')

