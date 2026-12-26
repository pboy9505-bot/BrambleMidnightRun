"""Everything that can touch Bramble must be drawn. Removes each thing from the picture and checks that the picture changes."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent; ok = True
JS = r"""(lv)=>{const G=game,T=32,cv=document.getElementById('c'),c=cv.getContext('2d'),Z=cv.height/360,N=Math.round(32*Z),out={},ts=['grump','hog','nut','bat','owl','jack','yeti','fish','boss','pend','press','ice','key','coal','gift','lamp','tree','sled','flue','santa','deer','ball'];G.stop=true;G.god=true;
const grab=(x,y,w,h)=>{const r=Math.random;Math.random=()=>.5;G.draw();Math.random=r;return c.getImageData(x,y,w,h).data};
for(const t of ts){G.start(lv);for(let i=0;i<140;i++)G.step();const s=G.s,L=s.L;let e;if(t=='ball'){const j=L.ents.find(e=>e.t=='jack');if(!j)continue}else{e=L.ents.find(e=>e.t==t);if(!e)continue}
 let best=0,n=0;const src=t=='ball'?L.ents.find(e=>e.t=='jack'):e;
 for(let k=0;k<260;k++){s.p.x=Math.max(20,src.x-(t=='ball'?110:150));s.p.y=t=='ball'?src.y+src.h-s.p.h:Math.min(340,src.y+src.h-24);s.p.vx=s.p.vy=0;s.p.l=src.l;s.p.inv=999;G.step();if(k%6||src.dead)continue;
  s.cam.x=Math.max(0,src.x-cv.width/Z/2);s.cam.y=Math.max(-20,Math.min(18*T-360,src.y-180));s.p.y=-900;
  const box=o=>[Math.round((o.x-s.cam.x)*Z),Math.round((o.y-s.cam.y)*Z),Math.round(o.w*Z),Math.round(o.h*Z)];
  let o=e;if(t=='ball'){o=G.shots()[0];if(!o)continue}if(t=='fish'&&!e.up)continue;let[x,y,w,h]=box(o);h=Math.min(h,cv.height-Math.max(0,y));y=Math.max(0,y);if(x<0||x+w>cv.width||h<4)continue;
  const a=grab(x,y,w,h),px=o.x;o.x=-9999;const b=grab(x,y,w,h);o.x=px;let d=0;for(let q=0;q<a.length;q+=4)if(Math.abs(a[q]-b[q])+Math.abs(a[q+1]-b[q+1])+Math.abs(a[q+2]-b[q+2])>30)d++;best=Math.max(best,d/(w*h));n++}
 out[t]=n?+best.toFixed(2):'not on screen'}
// solid tiles: each kind must draw something
const L=(G.start(lv),G.s.L),kinds={};for(let i=0;i<140;i++)G.step();for(let y=2;y<12;y++)L.g[0][y].forEach((k,x)=>{if(!kinds[k]&&'#ISBGULTHKc<>=rnxy^'.includes(k)&&k!=' ')kinds[k]=[x,y]});
for(const k in kinds){const[x,y]=kinds[k],s=G.s;s.p.y=-900;s.cam.x=Math.max(0,x*T-300);s.cam.y=Math.max(0,y*T-200);const X=Math.round((x*T-s.cam.x)*Z),Y=Math.round((y*T-s.cam.y)*Z);if(X<0||X+N>cv.width)continue;L.g[1][y][x]=' ';const a=grab(X,Y,N,N);L.g[0][y][x]=' ';const b=grab(X,Y,N,N);L.g[0][y][x]=k;let d=0;for(let q=0;q<a.length;q+=4)if(Math.abs(a[q]-b[q])+Math.abs(a[q+1]-b[q+1])+Math.abs(a[q+2]-b[q+2])>30)d++;out['tile '+k]=+(d/(N*N)).toFixed(2)}
return out}"""
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width':1100,'height':620}); er = []; g.on('pageerror', lambda e: er.append(str(e))); g.goto((root/'index.html').as_uri()); g.wait_for_timeout(300)
    # switch-style blocks are only an outline while off, so they get a lower bar
    for i in range(12):
        r = g.evaluate(JS, i); bad = {k: v for k, v in r.items() if v == 'not on screen' or v < (.05 if k in ('tile x','tile y','tile r','tile n') else .15)}; print(i+1, 'checked', len(r), 'INVISIBLE' if bad else 'all drawn', bad or '', flush=True); ok &= not bad
    print(er); ok &= not er; b.close()
sys.exit(0 if ok else 1)
