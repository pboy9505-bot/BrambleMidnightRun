"""Checks the phone layouts and thumb controls with real touch events."""
import pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent; shots = root/'shots'; shots.mkdir(exist_ok=True)
ok = True
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h in (('portrait',390,780),('small',360,600),('landscape',844,390),('smallland',640,340)):
        c = b.new_context(viewport={'width':w,'height':h}, has_touch=True, is_mobile=True, device_scale_factor=2)
        g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)))
        g.goto((root/'index.html').as_uri()); g.wait_for_timeout(500); g.screenshot(path=shots/f'm_{name}_menu.png')
        g.tap('[data-a="begin"]'); g.wait_for_timeout(700); assert g.evaluate("!!game.tale"); g.touchscreen.tap(w/2, 120); g.wait_for_timeout(300); assert g.evaluate("game.s.mode") == 'map'; g.evaluate('game.start(0)'); g.wait_for_timeout(200); cdp = c.new_cdp_session(g)
        g.touchscreen.tap(w/2, 120); g.wait_for_timeout(500)
        box = lambda k: g.evaluate("k=>{const r=document.querySelector(`[data-k=${k}]`).getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2,r.x,r.right,r.y,r.bottom]}", k)
        t = lambda typ, pts: cdp.send('Input.dispatchTouchEvent', {'type':typ,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(pts)]})
        K = lambda: g.evaluate("({...game.K})")
        L, R, F, J, D = (box(k) for k in ('left','right','fire','jump','down')); res = {}
        x0 = g.evaluate("game.s.p.x")
        t('touchStart', [R[:2]]); g.wait_for_timeout(250); res['right'] = K()['right'] == 1 and g.evaluate("game.s.p.x") > x0
        t('touchStart', [R[:2], F[:2]]); g.wait_for_timeout(50); k = K(); res['two thumbs'] = k['right'] == 1 and k['fire'] == 1 and k['jump'] == 0
        t('touchMove', [R[:2], [(F[3]+J[2])/2, F[1]]]); g.wait_for_timeout(60); k = K(); res['run+jump'] = k['fire'] == 1 and k['jump'] == 1 and k['right'] == 1
        g.screenshot(path=shots/f'm_{name}_play.png')
        t('touchMove', [[L[0], L[1]], J[:2]]); g.wait_for_timeout(50); k = K(); res['slide left'] = k['left'] == 1 and k['right'] == 0 and k['fire'] == 0 and k['jump'] == 1
        t('touchEnd', []); g.wait_for_timeout(50); res['released'] = not any(K().values())
        res['on screen'] = all(v[2] >= 0 and v[3] <= w and v[4] >= 0 and v[5] <= h for v in (L,R,F,J,D))
        res['no scroll'] = g.evaluate("document.documentElement.scrollWidth<=innerWidth&&document.documentElement.scrollHeight<=innerHeight")
        cdp.send('Emulation.setCPUThrottlingRate', {'rate':4})
        ms = g.evaluate("()=>{game.stop=true;game.god=true;const t=performance.now();for(let i=0;i<120;i++){game.step();game.draw()}return (performance.now()-t)/120}")
        print(name, res, f'{ms:.1f} ms a frame at 4x slowdown', er); ok &= all(res.values()) and not er; c.close()
    b.close()
sys.exit(0 if ok else 1)
