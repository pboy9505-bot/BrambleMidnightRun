"""Bounces on every drum in the real game, small and big, with no power-ups. Whatever a drum can throw Bramble up to while Jump is
held, it must also reach when Jump is only tapped or not pressed at all."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
JS = r"""(lv)=>{const G=game,T=32,K=G.K,out=[];G.stop=true;G.god=true;
 const go=(x,y,big,mode,dir,wait)=>{G.start(lv);for(let i=0;i<134;i++)G.step();const s=G.s,p=s.p,L=s.L;L.auto=0;for(let i=L.ents.length;i--;)if(L.ents[i].t!='tree')L.ents.splice(i,1);p.pw=big;p.suit='';p.h=big?30:22;p.l=0;p.x=x*T+5;p.y=y*T-p.h-30;p.vx=p.vy=0;for(const k in K)K[k]=0;let b=0;
  for(let i=0;i<260;i++){if(!b&&p.vy<-9){b=i+1;K.jump=mode=='hold'?1:0}if(!b&&mode=='hold')K.jump=1;if(mode=='tap'&&b){if(i==b+3){G.hit.jump=1;K.jump=1}if(i==b+7)K.jump=0}const t=b?i-b:-1;K.right=dir>0&&t>=wait?1:0;K.left=dir<0&&t>=wait?1:0;G.step();if(b&&t>3&&p.gr)return[Math.floor((p.x+11)/T),Math.round((p.y+p.h)/T)];if(p.dead)return null}return null};
 G.start(lv);const g=G.s.L.g[0].map(r=>[...r]);for(let y=3;y<18;y++)for(let x=0;x<g[0].length;x++)if(g[y][x]=='T'){const reach={},tight=[];for(const big of[0,1])for(const m of['hold','tap','none']){const top={};for(const d of[1,-1])for(const w of[0,8,16,24]){const r=go(x,y,big,m,d,w);if(r&&r[1]<=y-3){const k=(d>0?'right':'left')+' row '+r[1];top[k]=(top[k]||0)+1}}reach[m+big]=Object.keys(top);// ledges that only the drum can reach should not need perfect timing
 if(m=='none')for(const k in top){const row=+k.split(' ')[2],best=Math.max(top['right row '+row]||0,top['left row '+row]||0);if(row<Math.min(y-5,8)&&best<2)tight.push((big?'big ':'small ')+k)}}
  const miss=[];for(const big of[0,1])for(const k of reach['hold'+big])for(const m of['tap','none'])if(!reach[m+big].includes(k))miss.push((big?'big ':'small ')+m+' misses '+k);out.push({drum:[x,y],up:reach.hold0,miss,tight})}return out}"""
ok = True
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(); g.goto((root/'index.html').as_uri()); g.wait_for_timeout(300)
    for i in ([int(a) - 1 for a in sys.argv[1:]] or range(12)):
        for d in g.evaluate(JS, i): print(i+1, json.dumps(d), flush=True); ok &= not d['miss'] and not d['tight']
    b.close()
print('ok' if ok else 'PROBLEMS'); sys.exit(0 if ok else 1)
