from playwright.sync_api import sync_playwright
from pathlib import Path
import os

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from tempfile import TemporaryDirectory
from threading import Thread
import subprocess

root = Path(__file__).resolve().parent
assets = ['index.html', 'orbit.css', 'play.js', 'rules.js']
modes = [('ice-orbit-game',False),('ice-orbit-game',True)]
with TemporaryDirectory() as tmp, sync_playwright() as pw:
    site = Path(tmp)
    current = site/'ice-orbit-game'
    current.mkdir()
    for name in assets:
        (current/name).write_bytes((root/name).read_bytes())
    if (root/'.git').exists():
        original = site/'keyboard'
        original.mkdir()
        for name in assets:
            data = subprocess.check_output(['git','show','b66abdbd292fcc941461361adeb9b5b9fea07995:'+name], cwd=root)
            (original/name).write_bytes(data)
        modes.insert(0,('keyboard',False))
    handler = partial(SimpleHTTPRequestHandler, directory=str(site))
    server = ThreadingHTTPServer(('127.0.0.1',0),handler)
    Thread(target=server.serve_forever,daemon=True).start()
    base = 'http://127.0.0.1:' + str(server.server_port) + '/'

    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_BIN'))
    for protocol in ['http','file']:
        for version,touch in modes:
            page=browser.new_page(viewport={'width':390,'height':844} if touch else {'width':1280,'height':940},
                                  is_mobile=touch,has_touch=touch)
            errors=[]
            page.on('pageerror',lambda err:errors.append(err))
            path=version+'/index.html'
            page.goto(base+version+'/' if protocol=='http' else (site/path).as_uri())
            assert page.locator('nav button').count() == (0 if version=='keyboard' else 5)
            assert page.evaluate("getComputedStyle(document.querySelector('#map')).display==='grid'")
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
    server.shutdown()
    server.server_close()
