from pathlib import Path
from playwright.sync_api import sync_playwright
import openpyxl,ezdxf,struct,tempfile,xml.etree.ElementTree as ET
with sync_playwright() as pw,tempfile.TemporaryDirectory() as tmp:
    b=pw.chromium.launch()
    p=b.new_page(viewport={'width':1600,'height':1000})
    p.set_default_timeout(5000)
    errors=[]
    p.on('pageerror',lambda e: (errors.append(str(e)),print('Error',e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    p.evaluate("""()=>{
     const d=JSON.parse(localStorage['mireforma-v2']),s=d.list[d.i],r=s.rooms[0];
     r.items=[];s.rooms=[r];s.cur=r.id;
     r.ins={p:[{id:'a',t:'switchred',x:10,y:20,z:140},{id:'b',t:'rj45',x:120,y:20,z:30},{id:'c',t:'wifi',x:220,y:120,z:210},{id:'d',t:'fria',x:30,y:20,z:50}],c:[]};
     s.pro={lines:[{name:'Prueba de exportación',q:2,unit:'m',price:25,vat:21}]};
     localStorage['mireforma-v2']=JSON.stringify(d)
    }""")
    p.reload()
    def click(id):
        p.locator('#'+id).evaluate('el=>el.click()')
    def file(id,ext):
        with p.expect_download() as dl: click(id)
        path=Path(tmp)/('plano.'+ext)
        dl.value.save_as(path)
        return path
    def field(n,attr,value):
        t=p.locator(f'[data-net="{n}"][data-attr="{attr}"]')
        if attr in ['cat6a','sourceHub']: t.select_option(index=value)
        else:
            t.fill(str(value))
            t.press('Tab')
    click('insbtn')
    click('insnet')
    field(0,'ports',4)
    for i in [1,2]:
        field(i,'sourceHub',1)
        field(i,'port',1)
    assert 'Puerto duplicado' in p.inner_text('#netEditor')
    field(2,'port',2)
    field(2,'cat6a',1)
    assert '2 libres' in p.inner_text('#netEditor')
    click('insclose')
    click('insauto')
    click('acceptPaths')
    click('insclose')
    p.reload()
    click('insbtn')
    click('insnet')
    assert '2 libres' in p.inner_text('#netEditor')
    assert 'Sin ruta automática' not in p.inner_text('#netEditor')
    click('insclose')
    click('inscalc')
    for key,val in [('changes',1),('airSpeed',2),('ua',100),('delta',15),('flow',.2),('speed',1),('dia',20),('friction',.02),('local',0),('length',10),('pressure',300),('rise',2)]:
        el=p.locator('[data-key="'+key+'"]').first
        el.fill(str(val))
        el.press('Tab')
    assert '278,354' in p.inner_text('#serviceCalc'),p.inner_text('#serviceCalc')
    click('insclose')
    p.reload()
    click('insbtn')
    click('insdossier')
    assert '278,354' in p.inner_text('#insprint')
    assert 'Transmisión (W) 1500' in p.inner_text('#insprint')
    click('insclose')
    click('insmaps')
    p.select_option('#mapLayer',label='Agua fría')
    assert 'Toma de agua fría' in p.inner_text('#mapPreview')
    p.select_option('#mapLayer',label='Red y datos')
    svg=ET.parse(file('mapSvg','svg'))
    assert len(svg.findall('.//{http://www.w3.org/2000/svg}polyline'))==2
    png=file('mapPng','png').read_bytes()
    assert png[:4]==b'\x89PNG' and max(struct.unpack('>II',png[16:24]))==4096
    doc=ezdxf.readfile(file('mapDxf','dxf'))
    assert len(doc.modelspace().query('CIRCLE'))==3
    assert len(doc.modelspace().query('LINE[layer=="red6a"]'))>=1
    assert not doc.audit().has_errors
    click('insclose')
    click('qbtn')
    book=openpyxl.load_workbook(file('qxls','xlsx'))
    assert book.sheetnames==['Resumen','Partidas','Materiales','Estancias']
    assert list(book['Partidas'].values)[-1][-1]==50
    assert book['Resumen']['B3'].data_type=='n'
    assert any('Cat 6A' in row[1] for row in list(book['Materiales'].values)[1:])
    assert not errors,errors
    print('OK · puertos, duplicados, Cat 6A, rutas, agua fría, SVG, PNG 4096, DXF y XLSX')
    b.close()
