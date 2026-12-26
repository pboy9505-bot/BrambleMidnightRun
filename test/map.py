"""Walks the map: every stop can be reached and entered by keys, by tap and by thumb buttons, locked stops stay locked, and
finishing a level lights its tree and sends Bramble on. Pass a folder to save pictures."""
import pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent; out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None; ok = True
JS = r"""()=>{const G=game,o={},K=G.K,n=(k,f)=>{for(let i=0;i<k;i++){G.step();if(f&&f())return true}return false},off=()=>{for(const k in K)K[k]=0},S=G.save;G.stop=true;
 S.open=12;S.done=0;G.map({at:0});n(20);
 // the arrow that points at the next stop gets there, all the way up and all the way back
 const go=(from,to,key)=>{off();const[a,b]=[G.SPOT[from],G.SPOT[to]],dx=b[0]-a[0];K[key||(dx>0?'right':'left')]=1;const r=n(300,()=>G.walk.to.length);off();const t=G.walk.to[0];n(400,()=>!G.walk.to.length);return r&&t==to&&G.walk.n==to};
 o.up=[...Array(11).keys()].filter(i=>!go(i,i+1));o.down=[...Array(11).keys()].map(i=>11-i).filter(i=>!go(i,i-1,i==8||i==4?'down':''));G.map({at:8});n(20);o.corner=go(8,7,'left');G.map({at:4});n(20);o.corner2=go(4,3,'right');
 // taps: far along the path in one go, then a second tap goes in
 const tap=i=>{const[x,y,z]=G.mapView(),[a,b]=G.SPOT[i];G.mapTap((a-x)*z,(b-y)*z)};G.map({at:2});n(20);tap(4);n(900,()=>!G.walk.to.length);o.tapFar=G.walk.n==4;tap(3);n(900,()=>!G.walk.to.length);o.tapBack=G.walk.n==3;tap(3);n(3);o.tapIn=G.s.mode=='card'&&G.s.cur==3;
 // every stop starts its own level
 o.wrong=[...Array(12).keys()].filter(i=>{G.map({at:i});n(20);G.hit.jump=1;n(2);return!(G.s.mode=='card'&&G.s.cur==i)});
 S.open=3;G.map({at:2});n(20);K.right=1;n(60);off();o.locked=G.walk.n==2&&!G.walk.to.length;tap(3);n(5);o.lockedTap=G.walk.n==2&&!G.walk.to.length;
 // finishing level 3 for the first time
 S.open=4;G.map({won:2,first:1,carry:1});n(40);o.waits=G.walk.n==2&&!G.walk.done;n(20);o.lights=!!G.walk.done;n(600,()=>G.walk.lit<0&&!G.walk.to.length);o.movesOn=G.walk.n==3;
 S.open=6;G.map({won:2,carry:1});n(120);o.replayStays=G.walk.n==2;
 G.map({fresh:1,wide:1});n(500,()=>!G.walk.to.length&&G.walk.n==0);o.first=G.walk.n==0;return o}"""
with sync_playwright() as p:
    b = p.chromium.launch(); er = []; g = b.new_page(viewport={'width':1100,'height':620}); g.on('pageerror', lambda e: er.append(str(e))); g.goto((root/'index.html').as_uri()); g.wait_for_timeout(300)
    r = g.evaluate(JS); print(r); ok &= all((v == [] if k in ('up','down','wrong') else v) for k, v in r.items())
    # real input on a phone, both ways up: walk with a thumb, go in, and come back by the pause screen
    for n, w, h in (('port',390,844),('land',844,390),('small',667,340)):
        c = b.new_context(viewport={'width':w,'height':h}, has_touch=True, is_mobile=True); q = c.new_page(); q.on('pageerror', lambda e: er.append(str(e))); q.goto((root/'index.html').as_uri()); q.evaluate("localStorage.setItem('bramble3',JSON.stringify({open:5,gifts:Array.from({length:12},(_,i)=>i<3?[0,1]:[]),best:0,seen:1}))"); q.reload(); q.wait_for_timeout(400)
        q.tap('[data-a=begin]'); q.wait_for_timeout(2600); a = q.evaluate("[game.s.mode,game.walk.n]")
        if out: q.screenshot(path=out/f'map_{n}.png')
        d = q.evaluate("(()=>{const r=document.querySelector('[data-k=right]').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()"); cdp = c.new_cdp_session(q)
        cdp.send('Input.dispatchTouchEvent', {'type':'touchStart','touchPoints':[{'x':d[0],'y':d[1]}]}); q.wait_for_timeout(120); cdp.send('Input.dispatchTouchEvent', {'type':'touchEnd','touchPoints':[]}); q.wait_for_timeout(300)
        e = q.evaluate("(()=>{const[x,y,z]=game.mapView(),[a,b]=game.SPOT[3],c=document.getElementById('c').getBoundingClientRect(),s=c.height/360;return[c.x+(a-x)*z*s,c.y+(b-y)*z*s]})()"); q.wait_for_timeout(1800); q.touchscreen.tap(*[max(5, v) for v in e]); q.wait_for_timeout(2200); f = q.evaluate("game.walk.n")
        t = q.evaluate("(()=>{const c=document.getElementById('c').getBoundingClientRect();return[c.x+c.width/2,c.y+c.height*.1]})()"); q.touchscreen.tap(*t); q.wait_for_timeout(2800); i = q.evaluate("[game.s.mode,game.s.cur]"); q.tap('#pause'); q.wait_for_timeout(200); q.tap('[data-a=map]'); q.wait_for_timeout(400); j = q.evaluate("[game.s.mode,game.walk.n]"); q.tap('#pause'); q.wait_for_timeout(200); k = q.evaluate("game.s.mode")
        print(n, a, f, i, j, k); ok &= a == ['map', 4] and i == ['play', f] and j == ['map', f] and k == 'menu' and f in (3, 4); c.close()
    print('errors', er); ok &= not er; b.close()
print('ok' if ok else 'PROBLEMS'); sys.exit(0 if ok else 1)
