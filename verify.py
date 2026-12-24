from playwright.sync_api import sync_playwright
from pathlib import Path
import os

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_BIN'))
    for protocol in ['http','file']:
        for version,touch in [('antes',False),('despues',False),('despues',True)]:
            page=browser.new_page(viewport={'width':390,'height':844} if touch else {'width':1280,'height':940},
                                  is_mobile=touch,has_touch=touch)
            errors=[]
            page.on('pageerror',lambda err:errors.append(err))
            path=version+'/index.html'
            page.goto('http://127.0.0.1:8000/'+path if protocol=='http' else Path(path).resolve().as_uri())
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            if touch:
                assert page.evaluate('navigator.maxTouchPoints>0')
                assert page.locator('nav').bounding_box()['y']+52<=844
            page.evaluate("""() => { window.draws=0; new MutationObserver(records=>window.draws+=records.length).observe(document.querySelector("#map"),{childList:true}); }""")
            def press(key):
                before=page.evaluate("window.draws")
                if touch:
                    page.locator('[data-key="'+key+'"]').tap()
                else:
                    page.keyboard.press(key)
                assert page.evaluate("window.draws")==before+1
            def read():
                return page.evaluate("""() => [document.querySelector('#map svg').parentNode,
                 ...['moves','stars','score'].map(id=>parseInt(document.getElementById(id).textContent))]
                 .map((x,i)=>i?x:[...document.querySelector('#map').children].indexOf(x))""")
            press('ArrowLeft')
            assert read()==[0,0,0,0]
            for n,(key,pos,stars) in enumerate(zip(['Right','Down','Left','Up','Right','Down','Right'],
                                                    [3,38,35,21,25,46,48],[0,1,2,2,3,4,4]),1):
                press('Arrow'+key)
                assert read()==[pos,n,stars,550 if n==7 else stars*100],read()
                if n==3 and protocol=='http':
                    page.screenshot(path=version+('-390' if touch else '-1280')+'.png')
            assert 'completa' in page.inner_text('output')
            press('ArrowLeft')
            assert read()==[48,7,4,550]
            press('r')
            assert read()==[0,0,0,0]
            for i in range(10):
                press('ArrowLeft' if i%2 else 'ArrowRight')
            assert 'Sin impulsos' in page.inner_text('output')
            press('r')
            assert read()==[0,0,0,0] and not errors
            print('PASS',protocol,version,'tap' if touch else 'keyboard','7 moves, 550 points, loss and resets')
            page.close()
    browser.close()
