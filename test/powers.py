"""Checks the suits, the magnet, the intro and ending, and that old saves carry over."""
import pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
JS = r"""()=>{const G=game,T=32,K=G.K,o={};G.stop=true;G.god=false;const n=(k,f)=>{for(let i=0;i<k;i++){G.step();if(f&&f())return true}return false};
const fresh=()=>{for(const k in K)K[k]=0;G.start(0);n(160);const s=G.s;s.L.ents.length=0;s.p.x=5*T;n(5);return s};
const give=(s,k)=>{s.L.ents.push({t:'pow',k,l:0,x:s.p.x,y:s.p.y-4,w:24,h:24,vx:0,vy:0,a:20});n(4)};
let s=fresh();give(s,'skate');o.skateBig=s.p.pw==2&&s.p.suit=='skate';s.L.g[0][11][9]=s.L.g[0][10][9]='B';const g={t:'grump',l:0,x:s.p.x+60,y:11*T+6,w:28,h:26,vx:0,vy:0,a:0};s.L.ents.push(g);const x0=s.p.x;K.right=1;G.hit.fire=1;n(1);K.right=0;n(16);o.dashFar=s.p.x-x0>90;o.dashKills=!!g.dead;s.p.x=7.6*T;n(50);K.right=1;G.hit.fire=1;n(12);K.right=0;o.dashSmashes=s.L.g[0][11][9]==' ';
s=fresh();give(s,'kite');G.hit.jump=1;K.jump=1;n(20);const y1=s.p.y;K.jump=0;n(2);G.hit.jump=1;K.jump=1;n(3);o.doubleJump=s.p.vy<-7;n(60);o.glides=s.p.vy<=2.01&&!s.p.gr;K.jump=0;
s=fresh();give(s,'cane');for(let y=3;y<12;y++)s.L.g[0][y][7]='S';s.p.x=5.6*T;K.right=1;G.hit.jump=1;K.jump=1;n(34);K.jump=0;n(6);o.clings=!!s.p.cling&&s.p.vy<=1.51;G.hit.jump=1;n(2);o.wallJumps=s.p.vy<-8&&s.p.vx<0;K.right=0;
s=fresh();give(s,'magnet');const c={t:'coal',l:0,x:s.p.x+140,y:s.p.y-60,w:16,h:16,a:0};s.L.ents.push(c);n(40);o.magnet=!!c.dead;
s=fresh();give(s,'mitt');const e={t:'grump',l:0,x:s.p.x+4,y:s.p.y,w:28,h:26,vx:0,vy:0,a:0};s.L.ents.push(e);n(2);o.hitToBig=s.p.pw==1&&!s.p.dead;s.p.inv=0;e.x=s.p.x+2;n(2);o.hitToSmall=s.p.pw==0&&!s.p.dead;
let ended=0;G.tell('intro',()=>ended++);let f=0;while(!ended&&f++<2000)G.step();o.introEnds=ended==1;o.introSeconds=(f/60).toFixed(0);ended=0;f=0;G.tell('end',()=>ended++);while(!ended&&f++<2000)G.step();o.endingEnds=ended==1;
s=fresh();return o}"""
ok = True
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(viewport={'width':1000,'height':600}); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)))
    url = (root/'index.html').as_uri(); g.goto(url); g.wait_for_timeout(300); r = g.evaluate(JS); print(r); ok &= all(r.values())
    g.evaluate("localStorage.removeItem('bramble3');localStorage.setItem('bramble2',JSON.stringify({open:5,gifts:[[0,1],[],[2],[],[4]],best:12300}))"); g.reload(); g.wait_for_timeout(300)
    m = g.evaluate("[document.querySelectorAll('.lv:not(:disabled)').length,document.querySelector('.ov p').innerText]"); print('old save', m); ok &= m[0] == 12 and '012300' in m[1]
    g.evaluate("localStorage.clear()"); g.reload(); g.wait_for_timeout(300); g.click('[data-a=begin]'); g.wait_for_timeout(900); a = g.evaluate("!!game.tale"); g.keyboard.press('Space'); g.wait_for_timeout(300); d = g.evaluate("[!!game.tale,game.s.mode]"); print('intro', a, 'skipped to', d); ok &= a and d[0] is False and d[1] == 'card'
    g.reload(); g.wait_for_timeout(300); st = g.evaluate("!!document.querySelector('[data-a=story]')"); print('story button', st); ok &= st
    m = b.new_context(viewport={'width':740,'height':340}, has_touch=True, is_mobile=True).new_page(); m.goto(url); m.evaluate("localStorage.setItem('bramble3',JSON.stringify({open:12,gifts:Array.from({length:12},()=>[]),best:99,seen:1}))"); m.reload(); m.wait_for_timeout(500); m.screenshot(path=root/'shots/menu_land.png'); m.set_viewport_size({'width':390,'height':780}); m.wait_for_timeout(300); m.screenshot(path=root/'shots/menu_port.png')
    print(er); ok &= not er; b.close()
sys.exit(0 if ok else 1)
