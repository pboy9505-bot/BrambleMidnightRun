"""Renders every sound effect, checks it is audible on a phone speaker and not clipped, and checks the songs and triggers."""
import pathlib, re, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent; src = (root/'index.html').read_text(); ok = True
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); g = b.new_page(viewport={'width':1000,'height':600}); er = []; g.on('pageerror', lambda e: er.append(str(e)))
    g.goto((root/'index.html').as_uri()); g.wait_for_timeout(300); g.click('[data-a=begin]'); g.wait_for_timeout(300)
    keys = g.evaluate("Object.keys(game.SFX)"); used = set(re.findall(r"sfx\('(\w+)'", src)) | {'mitt','skate','cane','kite','magnet','bell','dust','grow','cocoa'} - {'cocoa'}
    print(len(keys), 'sounds; missing:', used - set(keys), 'never used:', set(keys) - used); ok &= not (used - set(keys))
    r = g.evaluate("async()=>{const o={};for(const k in game.SFX)o[k]=await game.renderSound(k);return o}")
    quiet = {k: round(v['phone'],3) for k, v in r.items() if v['phone'] < .02}; loud = {k: round(v['pk'],2) for k, v in r.items() if v['pk'] > .98}
    print('quiet', quiet, 'loud', loud); print({k: (round(r[k]['pk'],2), round(r[k]['phone'],2), round(r[k]['len'],2)) for k in ('drum','launch','jump','stomp','coal','step','gust','slam')}); ok &= not quiet and not loud
    songs = g.evaluate("game.LV.map(l=>[l.name,l.song])"); print(*songs, sep='\n')
    other = re.findall(r"play\((?:\w+(?:\.\w+)?\?)?'(\w+)'(?::'(\w+)')?\)", src); allp = [s[1] for s in songs] + [x for t in other for x in t if x]; print('other music', other)
    table = g.evaluate("Object.entries(game.songs).map(([k,s])=>[k,s.len/s.bar,s.ch.length,Object.values(s.at).every(n=>n[0]>100&&n[0]<1000),s.len*30/s.bpm])"); print(*table, sep='\n')
    ok &= len(set(allp)) == len(allp) and set(allp) == {t[0] for t in table} and all(t[1] == t[2] and t[3] for t in table); print('no song used twice:', len(set(allp)) == len(allp))
    # play level 1 for real and record which sounds fire
    f = g.evaluate("""()=>{const G=game,S=G.SFX,h={};for(const k in S){const o=S[k];S[k]=a=>{h[k]=(h[k]||0)+1;return o(a)}}window.heard=h;G.god=true;G.start(0)}""")
    g.wait_for_timeout(2600); g.keyboard.down('ArrowRight')
    for _ in range(9): g.keyboard.down('Space'); g.wait_for_timeout(380); g.keyboard.up('Space'); g.wait_for_timeout(420)
    g.keyboard.up('ArrowRight'); g.wait_for_timeout(2500); g.evaluate("game.s.p.l=0;game.s.p.vy=0;game.s.p.x=38.2*32;game.s.p.y=200"); g.wait_for_timeout(900); g.evaluate("game.s.p.x=49.2*32;game.s.p.y=250;game.s.p.vy=0"); g.wait_for_timeout(1200)
    h = g.evaluate("window.heard"); print(h); ok &= all(h.get(k) for k in ('step','jump','land','coal','drum','launch'))
    print(er); ok &= not er; b.close()
sys.exit(0 if ok else 1)
