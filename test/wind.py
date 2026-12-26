"""Crosses every updraft in the real game with no power-ups: small and big, walking and running, with Jump tapped or held, leaving the
ledge at different moments. Each must land Bramble on the far side."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
JS = r"""(lv)=>{const G=game,T=32,K=G.K,out=[];G.stop=true;G.god=true;G.start(lv);const U=G.s.L.winds.filter(w=>w[3]),g0=G.s.L.g[0].map(r=>[...r]),stand=(x)=>{const o=[];for(let y=2;y<18;y++)if('#ISBGT=cxyT<>'.includes(g0[y][x])&&g0[y][x]!=' '&&g0[y-1][x]==' ')o.push(y);return o};
 for(const w of U){let a=w[0];while(a>w[0]-14&&!stand(a).length)a--;const ys=stand(a);if(!ys.length)continue;const y=ys[0],fails=[];let n=0,ok=0;
  for(const big of[0,1])for(const run of[0,1])for(const jump of['tap','hold'])for(const early of[2,12,24]){G.start(lv);for(let i=0;i<134;i++)G.step();const s=G.s,p=s.p,L=s.L;L.auto=0;for(let i=L.ents.length;i--;)if(L.ents[i].t!='tree')L.ents.splice(i,1);
   for(const r of L.g[0])r.forEach((c,x)=>{if('xyc'.includes(c))r[x]='='});for(const k in K)K[k]=0;p.suit='';p.pw=big;p.h=big?30:22;p.l=0;p.x=(a+1)*T-64;let b=a;while(b>a-2&&stand(b-1).includes(y))b--;p.x=Math.max(b*T,(a+1)*T-70);p.y=y*T-p.h;p.vx=run?4.6:3.2;let j=0,r=null;K.right=1;K.run=run;
   for(let i=0;i<420;i++){if(!j&&p.x+22>=(a+1)*T-early+11){G.hit.jump=1;K.jump=1;j=i+1}if(j&&jump=='tap'&&i==j+3)K.jump=0;G.step();if(p.dead)break;if(j&&i>j+3&&p.gr){r=p.x;break}}
   n++;if(r!==null&&r+22>(w[1]+1)*T)ok++;else fails.push([big?'big':'small',run?'run':'walk',jump,early,p.dead?'fell '+(p.x/T).toFixed(0):'landed '+(r/T).toFixed(0)].join(' '))}
  for(const k in K)K[k]=0;out.push({wind:w.slice(0,2),from:[a,y],made:ok+'/'+n,fails})}return out}"""
ok = True
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(); g.goto((root/'index.html').as_uri()); g.wait_for_timeout(300)
    for i in ([int(a) - 1 for a in sys.argv[1:]] or range(12)):
        for d in g.evaluate(JS, i): d['fails'] = d['fails'][:6]; print(i+1, json.dumps(d), flush=True); ok &= not d['fails']
    b.close()
print('ok' if ok else 'PROBLEMS'); sys.exit(0 if ok else 1)
