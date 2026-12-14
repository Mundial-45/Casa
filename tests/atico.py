from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    p = browser.new_page(viewport={'width':1600,'height':1000})
    p.set_default_timeout(4000)
    errors = []
    p.on('pageerror', lambda e: errors.append(str(e)))
    p.goto((Path.cwd()/'index.html').as_uri())
    p.locator('[data-id="attic"]').first.evaluate('e=>e.click()')
    def edit(key,value):
        p.fill('#'+key,value)
        p.press('#'+key,'Tab')
    def verify():
        assert not errors, errors
        values = [float(p.input_value('#'+k)) for k in ('h','h2','h3')]
        assert values == [3.75,0,1.35], values
        assert '1,35' in p.text_content('#roofProfile')
    edit('h','3.75')
    edit('h2','0')
    edit('h3','1.35')
    verify()
    edit('h3','4')
    assert p.text_content('#roofError')
    verify()
    p.wait_for_timeout(800)
    p.reload()
    verify()
    browser.close()
    print('OK ático')
