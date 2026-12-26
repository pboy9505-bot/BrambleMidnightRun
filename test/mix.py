"""Records the real game output in level 1 and checks each enemy is clearly louder than the music."""
import pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent; ok = True
TAP = """(()=>{const o=AudioNode.prototype.connect;AudioNode.prototype.connect=function(d,...a){if(d===this.context.destination&&this.context instanceof AudioContext){const an=this.context.createAnalyser();an.fftSize=2048;o.call(this,an);window.tap=an}return o.call(this,d,...a)}})()"""
M = """([ms,voices])=>new Promise(r=>{const d=new Float32Array(2048),t0=performance.now(),v=[];const f=()=>{tap.getFloatTimeDomainData(d);let s=0,pk=0;for(const x of d){s+=x*x;pk=Math.max(pk,Math.abs(x))}const now=performance.now();if(!voices||log.some(t=>now-t>40&&now-t<320))v.push([Math.sqrt(s/2048),pk]);if(now-t0<ms)setTimeout(f,20);else{const a=v.map(x=>x[0]).sort((a,b)=>a-b);r({n:a.length,mean:a.reduce((x,y)=>x+y,0)/a.length,peak:Math.max(...v.map(x=>x[1]))})}};f()})"""
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); c = b.new_context(viewport={'width':1000,'height':600}); c.add_init_script(TAP)
    g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e))); g.goto((root/'index.html').as_uri()); g.wait_for_timeout(300)
    g.click('[data-a=begin]'); g.wait_for_timeout(500); g.evaluate('game.start(0)'); g.wait_for_timeout(2700)
    g.evaluate("()=>{game.god=true;window.log=[];for(const k in game.SFX)if(/_(idle|see)$/.test(k)){const o=game.SFX[k];game.SFX[k]=a=>{log.push(performance.now());return o(a)}}window.all=[...game.s.L.ents]}")
    g.evaluate("game.s.L.ents.length=0"); music = g.evaluate(M, [6000, False]); print('music alone', music)
    for t in ('grump','hog','nut'):
        g.evaluate("t=>{log.length=0;const s=game.s,e=all.find(e=>e.t==t);e.dead=0;e.x=10*32;e.y=12*32-e.h;e.vy=0;e.saw=0;s.L.ents.length=0;s.L.ents.push(e);s.p.x=5*32;s.p.vx=0}", t)
        r = g.evaluate(M, [7000, True]); ratio = r['mean']/music['mean']; print(t, r, f'{ratio:.1f}x the music'); ok &= ratio > 2.5 and r['peak'] < 1
        if t == 'grump': g.wait_for_function("game.s.L.ents[0].talk>14", timeout=8000); (root/'shots').mkdir(exist_ok=True); g.screenshot(path=root/'shots/talk.png')
    print(er); ok &= not er; b.close()
sys.exit(0 if ok else 1)
