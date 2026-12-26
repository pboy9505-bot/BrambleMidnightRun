"""Renders every sound effect, checks it is audible on a phone speaker and not clipped, and checks the songs and triggers."""
import pathlib, re, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent; src = (root/'index.html').read_text(); ok = True
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); g = b.new_page(viewport={'width':1000,'height':600}); er = []; g.on('pageerror', lambda e: er.append(str(e)))
    g.goto((root/'index.html').as_uri()); g.wait_for_timeout(300); g.click('[data-a=begin]'); g.wait_for_timeout(300)
    keys = g.evaluate("Object.keys(game.SFX)"); used = set(re.findall(r"sfx\('(\w+)'", src)) | {'mitt','skate','cane','kite','magnet','bell','dust','grow','cocoa'} - {'cocoa'}
    print(len(keys), 'sounds; missing:', used - set(keys), 'never used:', {k for k in keys if k not in used and '_' not in k}); ok &= not (used - set(keys))
    r = g.evaluate("async()=>{const o={};for(const k in game.SFX)o[k]=await game.renderSound(k);return o}")
    quiet = {k: round(v['phone'],3) for k, v in r.items() if v['phone'] < (.05 if '_' in k else .02)}; loud = {k: round(v['pk'],2) for k, v in r.items() if v['pk'] > 1.2}  # before the limiter on the live output; mix.py checks the real peak
    print('quiet', quiet, 'loud', loud); print({k: (round(r[k]['pk'],2), round(r[k]['phone'],2), round(r[k]['len'],2)) for k in ('drum','launch','jump','stomp','coal','step','gust','slam')}); ok &= not quiet and not loud
    songs = g.evaluate("game.LV.map(l=>[l.name,l.song])"); print(*songs, sep='\n')
    other = re.findall(r"play\((?:\w+(?:\.\w+)?\?)?'(\w+)'(?::'(\w+)')?\)", src); allp = [s[1] for s in songs] + [x for t in other for x in t if x] + g.evaluate('game.SCENES.map(s=>s.song)'); print('other music', other)
    table = g.evaluate("Object.entries(game.songs).map(([k,s])=>[k,s.len/s.bar,s.ch.length,Object.values(s.at).every(n=>n[0]>100&&n[0]<1000),s.len*30/s.bpm])"); print(*table, sep='\n')
    ok &= len(set(allp)) == len(allp) and set(allp) == {t[0] for t in table} and all(t[1] == t[2] and t[3] for t in table); print('no song used twice:', len(set(allp)) == len(allp))
    # play level 1 for real and record which sounds fire
    f = g.evaluate("""()=>{const G=game,S=G.SFX,h={};for(const k in S){const o=S[k];S[k]=a=>{h[k]=(h[k]||0)+1;return o(a)}}window.heard=h;G.god=true;G.start(0)}""")
    g.wait_for_timeout(2600); g.keyboard.down('ArrowRight')
    for _ in range(9): g.keyboard.down('Space'); g.wait_for_timeout(380); g.keyboard.up('Space'); g.wait_for_timeout(420)
    g.keyboard.up('ArrowRight'); g.wait_for_timeout(2500); g.evaluate("game.s.p.l=0;game.s.p.vy=0;game.s.p.x=118.2*32;game.s.p.y=200"); g.wait_for_timeout(900); g.evaluate("game.s.p.x=129.2*32;game.s.p.y=250;game.s.p.vy=0"); g.wait_for_timeout(1200)
    h = g.evaluate("window.heard"); print(h); ok &= all(h.get(k) for k in ('step','jump','land','coal','drum','launch'))
    # stand near each enemy without touching it: it must be heard on its own, then again when beaten
    v = g.evaluate("""()=>{const G=game,T=32,o={},h=window.heard;G.stop=true;G.god=true;const seen={};G.LV.forEach((l,i)=>{G.start(i);for(let k=0;k<140;k++)G.step();for(const e of G.s.L.ents)if(!(e.t in seen)&&'grump hog nut bat owl jack yeti fish boss'.includes(e.t)&&e.l==0)seen[e.t]=i});
     for(const t in seen){G.start(seen[t]);for(let k=0;k<140;k++)G.step();const s=G.s,e=s.L.ents.find(e=>e.t==t&&e.l==0),n=t=='boss'?(e.kind||'soot'):t;s.L.ents.splice(0,1e9,e);if(t=='boss')e.st='wait';for(const k in h)delete h[k];for(let k=0;k<330;k++){s.p.x=e.x-120;s.p.y=e.y-20;s.p.vx=s.p.vy=0;s.p.l=0;for(const k in G.heard)delete G.heard[k];G.step()}o[t]=Object.keys(h).filter(k=>k.startsWith(n+'_'))}return[seen,o]}""")
    print(v[0]); print(v[1]); ok &= len(v[1]) == 9 and all(v[1].values())
    h1 = g.evaluate("""()=>{const G=game,h=window.heard;G.start(0);for(let k=0;k<140;k++)G.step();for(const k in h)delete h[k];const s=G.s;s.p.x=11*32;for(let k=0;k<420;k++){s.p.vx=0;for(const k in G.heard)delete G.heard[k];G.step()}return Object.fromEntries(Object.entries(h).filter(([k])=>k.includes('_')))}""")
    print('level 1, standing still near the first enemy for 7 s:', h1); ok &= bool(h1.get('grump_idle') or h1.get('grump_see'))
    print(er); ok &= not er; b.close()
sys.exit(0 if ok else 1)
