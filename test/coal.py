"""Every coal over a floor must be collected just by walking, or be clearly above the antlers."""
import pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root/'index.html'; ok = True
JS = r"""(lv)=>{const G=game,T=32;G.stop=true;G.god=true;G.start(lv);for(let i=0;i<140;i++)G.step();const s=G.s,L=s.L,p=s.p,o={walk:0,jump:0,overPit:0,unclear:[]};
const under=e=>{const x=Math.floor((e.x+8)/T);let f=null;for(let y=Math.floor((e.y+8)/T)+1;y<18;y++)if('#ISBGULTHKc<>=xyrn'.includes(L.g[e.l][y][x])){f=y*T;break}for(const d of L.ents)if(d.t=='sled'&&d.l==e.l&&!d.dy){const a=Math.min(d.x0,d.x0+d.dx),b=Math.max(d.x0,d.x0+d.dx)+d.w;if(e.x+8>a&&e.x+8<b&&d.y0>e.y+8&&(f===null||d.y0<f))f=d.y0}return f};
const coals=L.ents.filter(e=>e.t=='coal'),keep=L.ents.filter(e=>e.t=='sled');
for(const e of coals){const f=under(e);if(f===null){o.overPit++;continue}const up=f-e.y-e.h;let got=true;
 for(const h of [22,30]){L.ents.splice(0,1e9,...keep,e);e.dead=0;p.pw=h==30?1:0;p.h=h;p.x=e.x-3;p.y=f-h-.01;p.vx=p.vy=0;p.l=e.l;p.dead=0;p.mag=0;p.hop=0;G.step();if(!e.dead)got=false}
 if(got)o.walk++;else if(up>=70)o.jump++;else o.unclear.push([(e.x/T).toFixed(1),(e.y/T).toFixed(1),e.l,Math.round(up)])}
 o.unclearCount=o.unclear.length;o.unclear=o.unclear.slice(0,4).join(' | ');return o}"""
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width':1100,'height':620}); g.goto(f.as_uri()); g.wait_for_timeout(300); tot = 0
    for i in range(12): r = g.evaluate(JS, i); tot += r['unclearCount']; print(i+1, r)
    print('unclear in total:', tot); b.close()
sys.exit(0 if tot == 0 else 1)
