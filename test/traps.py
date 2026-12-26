"""Finds dead ends: from everywhere Bramble can stand or drop to, small or big, there must be a way on to the finish or a chimney.
Uses no power-ups. Takes level numbers, or checks all twelve."""
import json, pathlib, re, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
FLY = re.search(r"const fly=.*?return null};", (root/'test/route.py').read_text(), re.S).group(0)  # the same jump physics as route.py
JS = r"""([lv,h])=>{const G=game,T=32;G.stop=true;G.god=true;G.start(lv);for(let i=0;i<140;i++)G.step();const L=G.s.L,w=22;L.auto=0;
let BO=0;const at=(l,x,y)=>G.at(l,x,y),full=c=>'#ISGULTHc<>xyrn'.includes(c)||(c=='B'&&!BO);const keys=[],sleds=L.ents.filter(e=>e.t=='sled');
for(const row of L.g[0])row.forEach((c,x)=>{if(c=='K')row[x]=' '});if(L.gate)L.f(0,L.gate[0],0,L.gate[1],12,' ');
FLY
const gx=L.ents.find(e=>e.t=='tree').x,flues=L.ents.filter(e=>e.t=='flue'&&e.l==0),nodes=new Map(),back=new Map(),kids=new Map(),q=[],good=[];
const id=s=>[Math.round(s.x/10),Math.round(s.y/8),s.l,s.drum?1:0,s.o].join();
const add=(s,from)=>{const k=id(s);if(!nodes.has(k)){nodes.set(k,s);back.set(k,[]);q.push(k);if((s.x+30>gx&&s.l==0)||flues.some(f=>s.l==f.l&&s.x+11>f.x+8&&s.x+11<f.x+56&&Math.abs(s.y+22-f.y)<3))good.push(k)}if(from){back.get(k).push(from);if(!kids.has(from))kids.set(from,new Set());kids.get(from).add(k)}};
add({x:64,y:12*T-22,l:0,o:0});
for(let i=0;i<q.length&&i<200000;i++){const k=q[i],s=nodes.get(k);BO=s.o;const to=e=>e&&add({x:e.x,y:e.y,l:e.l,drum:e.drum,sled:e.sled,o:s.o},k);
 if(s.sled){const e=s.sled,a=Math.min(e.x0,e.x0+e.dx),b=Math.max(e.x0,e.x0+e.dx)+e.w;for(let X=a;X<b-20;X+=24)add({...s,x:X},k)}
 for(const dir of[1,-1,0])for(const hold of s.drum?[60]:[60,14,5])to(fly(s,dir,hold,h));
 if(!s.drum)for(const dir of[1,-1]){let e=s;for(let n=0;n<4&&e&&Math.abs(e.y-s.y)<2;n++)e=fly({...e,drum:0},dir,0,h);to(e)}
 // pound through gingerbread underfoot
 if(!s.o&&at(s.l,Math.floor((s.x+11)/T),Math.floor((s.y+23)/T))=='B'){BO=1;const e=fly({...s,x:Math.floor((s.x+11)/T)*T+5},0,0,h);if(e)add({x:e.x,y:e.y,l:e.l,drum:e.drum,o:1},k)}}
const ok=new Set(good),st=[...good];while(st.length)for(const b of back.get(st.pop()))if(!ok.has(b)){ok.add(b);st.push(b)}
const spots={};for(const[k,s]of nodes)if(!ok.has(k)){const a=Math.floor(s.x/T/12)*12+','+Math.round((s.y+22)/T)+' lane '+s.l+(s.o?' via gingerbread':'');spots[a]=(spots[a]||0)+1}
// a drum has to throw him somewhere higher, not into a ceiling
const throws={};for(const[k,s]of nodes)if(s.drum){let x=Math.floor((s.x+11)/T);const y=Math.round((s.y+22)/T);if(at(s.l,x,y)!='T')x+=at(s.l,x+1,y)=='T'?1:-1;while(at(s.l,x-1,y)=='T')x--;const a='drum '+x+','+y;throws[a]=throws[a]||[...(kids.get(k)||[])].some(c=>nodes.get(c).y<s.y-90)}
for(const a in throws)if(!throws[a])spots[a]=1;
return{far:Math.round(Math.max(...[...nodes.values()].map(s=>s.x/T))),lv:lv+1,size:h==22?'small':'big',places:nodes.size,finish:good.length>0,stuck:spots}}""".replace('FLY', FLY)
ok = True
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(); g.goto((root/'index.html').as_uri()); g.wait_for_timeout(300)
    for i in ([int(a) - 1 for a in sys.argv[1:]] or range(12)):
        for h in (22, 30):
            r = g.evaluate(JS, [i, h]); print(json.dumps(r), flush=True); ok &= r['finish'] and not r['stuck']
    b.close()
sys.exit(0 if ok else 1)
