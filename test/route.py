"""Finds a real route through every level at walking speed with no power-ups, then plays it in the game.
Replans whenever a key, switch or missed jump changes things."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
JS = r"""([lv,budget])=>{const G=game,T=32,K=G.K,hit=G.hit;G.stop=true;G.god=true;G.falls.length=0;G.start(lv);for(let i=0;i<140;i++)G.step();
const FOES=['grump','hog','nut','bat','owl','jack','yeti','fish','ice','press','pend'];let L;const fresh=()=>{L=G.s.L;L.auto=0;L.ents.splice(0,1e9,...L.ents.filter(e=>!FOES.includes(e.t)&&e.t!='boss'));if(L.gate){for(let y=0;y<12;y++)for(let x=L.gate[0];x<L.gate[0]+L.gate[1];x++)L.g[0][y][x]=' ';L.arena=null;L.gate=null}};fresh();const w=22,at=(l,x,y)=>G.at(l,x,y),full=c=>'#ISBGULTHKc<>xy'.includes(c)||(c=='r'&&L.sw)||(c=='n'&&!L.sw);const log=[];
// one jump or step-off; returns where it lands
const fly=(s,dir,hold,h)=>{let x=s.x,y=s.y+22-h,vx=dir*3.47,vy=s.drum?-16.5:hold?-11.4-Math.abs(vx)*.16:0,l=s.l;const bumps=[];let key=0,edge=0,bo=0;
 for(let t=1;t<230;t++){vy=Math.min(vy+(vy<0?((t<hold||s.drum||bo)?.42:.95):.56),10.5);if(vy>=0)bo=0;const W=l==0&&L.winds.find(a=>x+11>a[0]*T&&x+11<a[1]*T+T);if(W){if(W[3]){const v=Math.max(-7.5,Math.min(2,(W[4]*T-y)*.14));bo=1;if(vy>v)vy=Math.max(v,vy-1.6)}if(W[2])x+=W[2]}
  x+=vx;if(vx){const tx=Math.floor((vx>0?x+w-.01:x)/T);for(let r=Math.floor(y/T);r<=Math.floor((y+h-.01)/T);r++)if(full(at(l,tx,r))){x=vx>0?tx*T-w:(tx+1)*T;break}}const A=Math.floor(x/T),B=Math.floor((x+w-.01)/T);
  const pb=y+h;y+=vy;for(const k of keys)if(Math.abs(k.x+13-x-11)<22&&Math.abs(k.y+13-y-h/2)<26)key=1;
  if(vy<0){const r=Math.floor(y/T);let c=null;for(let X=A;X<=B;X++)if(full(at(l,X,r))&&(c===null||Math.abs(X*T+16-x-11)<Math.abs(c*T+16-x-11)))c=X;if(c!==null){const X=c;if(at(l,X,r)=='L')bumps.push([X,r]);y=(r+1)*T;vy=0}continue}
  if(y>17.4*T)return null;const r=Math.floor((y+h)/T);let on=null;let od=99;for(let X=A;X<=B;X++){const c=at(l,X,r);if(c=='^')return null;const D=Math.abs(X*T+16-x-11);if((full(c)||(c=='='&&pb<=r*T+.5))&&D<od){on=c;od=D}}if(on&&od>22)edge=1;
  let fy=r*T,sled=null;if(!on)for(const e of sleds)if(e.l==l){const a=Math.min(e.x0,e.x0+e.dx),b=Math.max(e.x0,e.x0+e.dx)+e.w;if(x+w>a+6&&x<b-6&&pb<=e.y0+9&&y+h>=e.y0){on='sled';fy=e.y0;sled=e}}
  if(on){if(on=='H'){const hl=L.hills.find(([a,b])=>x/T>=a-1&&x/T<b);if(hl)return{x:(Math.floor((x+11)/T)+3)*T+5,y:7*T-22,l:1,t:t+42,on,bumps,key}}return{x,y:fy-22,l,t,on,sled,bumps,key,drum:on=='T'}}
  if(l==1&&!L.hills.some(([a,b])=>x+11>=a*T&&x+11<b*T))l=0}return null};
let keys=[],sleds=[];const id=s=>[Math.round(s.x/10),Math.round(s.y/8),s.l,s.drum?1:0].join();
const plan=(from)=>{keys=L.ents.filter(e=>e.t=='key'&&!e.dead);sleds=L.ents.filter(e=>e.t=='sled');const tree=L.ents.find(e=>e.t=='tree');const start={...from,p:null};const seen=new Map([[id(start),start]]),q=[start];let best=null,n=0,alt=null,altx=-1e9;const gx=tree.x;
 // breadth first, nearest to the goal column first within reason
 for(let qi=0;qi<q.length&&n++<60000;qi++){const s=q[qi];if(s.x+30>gx&&s.l==0){best=s;break}
  if(s.sled){const e=s.sled,a=Math.min(e.x0,e.x0+e.dx),b=Math.max(e.x0,e.x0+e.dx)+e.w;for(let X=a;X<b-20;X+=24){const m={x:X,y:s.y,l:s.l,sled:e,p:s,act:{ride:1}};if(!seen.has(id(m))){seen.set(id(m),m);q.push(m)}}}
  for(const dir of[1,-1,0])for(const hold of s.drum?[60]:[0,60,14,5]){if(!dir&&!hold)continue;const e=fly(s,dir,hold,22);if(!e||ban.has(id(s)+dir+','+hold))continue;
   if((e.key||e.bumps.length)&&(!alt||s.x>altx+200)){const h=e.bumps[0],k=h?h.join():'key';if((used.get(k+(L.sw?1:0)+'@'+(s.x/T/40|0))||0)<4)altx=s.x,alt={...e,p:s,act:{dir,hold},why:e.key?'key':'switch',tag:k+(L.sw?1:0)+'@'+(s.x/T/40|0)}}
   const m={x:e.x,y:e.y,l:e.l,drum:e.drum,sled:e.sled,on:e.on,t:e.t,p:s,act:{dir,hold}};const k=id(m);if(!seen.has(k)){seen.set(k,m);q.push(m)}}}
 const goal=best||alt;if(!goal)return{fail:Math.max(...q.map(a=>a.x/T))};const path=[];for(let s=goal;s&&s.p;s=s.p)path.unshift(s);return{path,why:best?'tree':alt.why,tag:alt&&alt.tag}};
const used=new Map(),ban=new Set();let frames=0,plans=0,far=0;const step=()=>{G.step();frames++;far=Math.max(far,G.s.p.x/T)};
const here=()=>{const p=G.s.p;return{x:p.x,y:p.y+p.h-22,l:p.l,drum:false,sled:L.ents.find(e=>e.t=='sled'&&p.gr&&Math.abs(e.y-p.y-p.h)<5&&p.x+22>e.x&&p.x<e.x+e.w)||null}};
const settle=()=>{for(let i=0;i<200&&!G.s.p.gr&&!G.s.p.dead;i++)step()};
while(frames<budget&&plans++<140){settle();const s=G.s,p=s.p;if(s.mode!='play')return{ok:false,why:s.mode,far:far.toFixed(0),falls:[...G.falls],log};s.p.inv=0;G.addLives();if(s.done)return{ok:true,sec:Math.round(frames/60),width:L.w,plans,falls:G.falls.length};if(p.dead){for(let i=0;i<120;i++)step();if(G.s.L!==L){fresh();if(G.falls.length>40)return{ok:false,width:L.w,far:far.toFixed(0),why:'keeps falling',falls:[...G.falls],log}}continue}
 if(G.s.L!==L)fresh();
 const r=plan(here());if(!r.path)return{ok:false,sw:L.sw,sec:Math.round(frames/60),pos:(G.s.p.x/T).toFixed(1),used:[...used],width:L.w,far:far.toFixed(0),stops:r.fail.toFixed(0),log};let bad=0,cur=null;if(!r.path.length){for(let i=0;i<60&&!G.s.done;i++){K.right=1;step()}K.right=0;continue}
 for(const n of r.path){cur=n;const p=G.s.p;if(n.act.ride){let ok=false;for(let i=0;i<500;i++){for(const k in K)K[k]=0;p.vx=0;const e=n.sled,X=Math.max(e.x+2,Math.min(e.x+e.w-24,n.x));p.x+=Math.max(-3,Math.min(3,X-p.x));step();if(p.dead)break;if(Math.abs(p.x-n.x)<9){ok=true;break}}if(!ok){bad=1;break}continue}
  if(!n.p.sled&&!n.p.drum)p.x=n.p.x;
  if(!n.p.drum){let w=0;for(;w<400;w++){const c=n.on,t=G.s.time+n.t;let good=true;if(c=='x'||c=='y')good=G.solAt(c,t)&&G.solAt(c,t+30);if(n.sled){const e=n.sled,k=.5-.5*Math.cos(t*.017+(e.ph??e.a)),X=e.x0+e.dx*k;good=n.x+16>X&&n.x+6<X+e.w}if(good)break;p.vx=0;for(const k in K)K[k]=0;step();if(!p.gr||p.dead)break}if(w>=400||p.dead){bad=1;break}}
  const d=n.act.dir;p.vx=d*3.3;if(!n.p.drum&&n.act.hold){hit.jump=1;K.jump=1}if(n.p.drum)K.jump=1;K.right=d>0?1:0;K.left=d<0?1:0;let i=0;for(;i<260;i++){if(d&&!p.gr)p.vx=d*3.3;if(i>=n.act.hold-1&&!n.p.drum)K.jump=0;step();if(p.dead||G.s.done||G.s.L!==L)break;if(p.gr)break;if(n.drum&&p.vy<-12&&i>4)break;if(p.hop){while(p.hop)step();break}}
  K.right=K.left=0;if(!n.drum)K.jump=0;p.vx=0;if(G.s.done)break;if(p.dead){bad=1;break}if(!n.drum&&(Math.abs(p.x-n.x)>14||Math.abs(p.y+p.h-22-n.y)>10)){bad=1;break}}
 K.jump=0;if(!bad&&r.why!='tree')used.set(r.tag,(used.get(r.tag)||0)+1);if(bad&&!cur.act.ride)ban.add(id(cur.p)+cur.act.dir+','+cur.act.hold);if(log.length<8&&bad)log.push(`from ${(cur.p.x/T).toFixed(1)},${(cur.p.y/T).toFixed(1)}${cur.p.on||''}${cur.p.drum?'drum':''} do ${JSON.stringify(cur.act)} want ${(cur.x/T).toFixed(1)},${(cur.y/T).toFixed(1)}${cur.on} got `+(G.s.p.x/T).toFixed(1)+','+(G.s.p.y/T).toFixed(1)+(G.s.p.dead?' fell':'')+(G.s.p.on||''))}
return{ok:!!G.s.done,width:L.w,far:far.toFixed(0),sec:Math.round(frames/60),falls:G.falls.length,plans,log}}"""
ok = True; only = [int(a) - 1 for a in sys.argv[1:]] or range(12)
with sync_playwright() as p:
    b = p.chromium.launch()
    for i in only:
        g = b.new_page(viewport={'width':1100,'height':620}); er = []; g.on('pageerror', lambda e: er.append(str(e))); g.goto((root/'index.html').as_uri()); g.wait_for_timeout(200)
        r = g.evaluate(JS, [i, 60*600]); print(i+1, json.dumps(r), er or '', flush=True); ok &= r['ok'] and not er; g.close()
    b.close()
sys.exit(0 if ok else 1)
