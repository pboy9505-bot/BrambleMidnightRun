"""Proves every present in every level can be reached, by searching all the jumps from every place Bramble can stand."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
JS = r"""(lv)=>{const G=game,T=32;G.stop=true;G.god=true;G.start(lv);for(let i=0;i<140;i++)G.step();const L=G.s.L,w=22;if(L.gate)L.f(0,L.gate[0],0,L.gate[1],12,' '); // boss gates open after the fight
const gifts=L.ents.filter(e=>e.t=='gift').map(e=>({id:e.id,l:e.l,x:e.x,y:e.y,w:e.w,h:e.h}));for(const e of L.ents)if(e.t=='secret')gifts.push({id:'s'+e.id,l:e.l,x:e.x,y:e.y,w:e.w,h:e.h});for(const R of L.rooms){const f=L.ents.find(e=>e.t=='flue'&&e.l==0&&e.to[1]/T>=R[0]&&e.to[1]/T<R[1]);if(f)gifts.push({id:'s'+R[2],l:0,x:f.x+12,y:f.y-12,w:40,h:10})}const boxes=[];for(const k in L.inb)if(L.inb[k]=='gift'){const[l,x,y]=k.split(',').map(Number);boxes.push({l,x,y,id:L.bg})}
const sleds=L.ents.filter(e=>e.t=='sled');const got={},need={};
const solid=(c,open)=>'#ISGULTHKc<>'.includes(c)?!(open&&c=='K'):c=='x'||c=='y'||c=='r'?true:c=='B'?!open:false;
const lamps=[64,...L.ents.filter(e=>e.t=='lamp').map(e=>e.x)];
// search around each prize from the checkpoint before it (route.py proves the checkpoints themselves can be reached)
const run=(suit,id,gx)=>{const from=Math.max(...lamps.filter(x=>x<=gx-60),64),lo=from-60*T,hi=gx+40*T;const seen=new Set(),q=[{x:from,y:12*T-22,l:0}];const at=(l,x,y)=>G.at(l,x,y);let n=0;
 while(q.length&&n++<60000){if(got[id])break;const s=q.pop();
  for(const h of [22,30])for(const dir of [-1,0,1])for(const sp of [3.5,5.4])for(const hold of [0,7,16,60])for(const open of [0,1])for(const pound of (hold==7?[0,1]:[0])){
   if(!dir&&sp>4)continue;let x=s.x,y=s.y+22-h,vx=dir*(hold==0?2.5:sp),vy=hold?-11.4-Math.abs(vx)*.16:0,l=s.l,cane=0,dj=suit=='kite';if(s.drum)vy=-16.5;
   for(let t=0;t<260;t++){vy=Math.min(vy+(vy<0?(t<hold||s.drum?.42:.95):.56),pound&&t>26?13:10.5);const W=l==0&&L.winds.find(a=>x+11>a[0]*T&&x+11<a[1]*T+T);if(W){if(W[3]&&y>W[4]*T)vy=Math.max(vy-1.05,-6.5);x+=W[2]}
    if(pound&&t>16)vx=0;let nx=x+vx,ex=vx>0?nx+w-.1:nx,hitw=false;for(const yy of [y,y+h-1])if(solid(at(l,Math.floor(ex/T),Math.floor(yy/T)),open))hitw=true;if(hitw){if(suit=='cane'&&t>4&&cane<9){cane++;vx=-vx;vy=-11;t=Math.min(t,2)}}else x=nx;
    if(dj&&vy>0&&t>10){dj=0;vy=-10}
    const pb=y+h;y+=vy;if(vy<0){const r=Math.floor(y/T);let c=false;for(const xx of [x+2,x+w-3])if(solid(at(l,Math.floor(xx/T),r),open)){c=true;const X=Math.floor((x+11)/T);for(const b of boxes)if(b.l==l&&b.x==X&&b.y==r)got[b.id]=got[b.id]||suit||'any'}if(c){y=(r+1)*T;vy=0}}
    for(const e of gifts)if(e.l==l&&x<e.x+e.w&&x+w>e.x&&y<e.y+e.h&&y+h>e.y)got[e.id]=got[e.id]||suit||'any';
    if(y>H()*T)break;if(vy<0)continue;const r=Math.floor((y+h)/T);let on=null;for(const xx of [x+2,x+w-3]){const c=at(l,Math.floor(xx/T),r);if(pound&&c=='B')continue;if(solid(c,open)||(c=='='&&pb<=r*T+.5))on=c}
    let fy=r*T;if(!on)for(const e of sleds)if(e.l==l){const a=Math.min(e.x0,e.x0+e.dx),b=Math.max(e.x0,e.x0+e.dx)+e.w;if(x+w>a&&x<b&&pb<=e.y0+9&&y+h>=e.y0){on='=';fy=e.y0;for(let X=a;X<b;X+=32)add(X,fy-22,l)}}
    if(on){if(on=='H'){const hl=L.hills.find(([a,b])=>x/T>=a-1&&x/T<b);if(hl)add((Math.floor((x+11)/T)+3)*T+5,7*T-22,1)}add(x,fy-22,l,on=='T');break}
    if(l==1&&!L.hills.some(([a,b])=>x+11>=a*T&&x+11<b*T)&&!L.hide.some(([a,b])=>x/T>=a&&x/T<b))l=0}}
  function add(x,y,l,drum){if(x<lo||x>hi)return;const k=[Math.round(x/14),Math.round(y/8),l,drum?1:0].join();if(!seen.has(k)){seen.add(k);q.push({x,y,l,drum})}}}
 function H(){return 18}return seen.size};
const ids=[...gifts.map(g=>g.id),...boxes.map(b=>b.id)];const gx=i=>{const e=gifts.find(g=>g.id==i);return e?e.x:boxes.find(b=>b.id==i).x*T};for(const s of ['','cane','kite'])for(const i of ids)if(!got[i])run(s,i,gx(i));
const bad=ids.filter(i=>!got[i]).map(i=>{const e=gifts.find(g=>g.id==i);return e?[i,(e.x/T).toFixed(1),(e.y/T).toFixed(1),e.l]:[i,'box']});
return{lv:lv+1,width:L.w,secrets:L.secs,total:ids.length,unique:new Set(ids).size,suits:ids.map(i=>got[i]||'NO').join(' '),bad}}"""
ok = True
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width':1100,'height':620}); g.goto((root/'index.html').as_uri()); g.wait_for_timeout(300)
    for i in ([int(a) - 1 for a in sys.argv[1:]] or range(12)):
        r = g.evaluate(JS, i); print(json.dumps(r), flush=True); ok &= not r['bad'] and r['total'] == r['unique'] == 5 + r['secrets']
    b.close()
sys.exit(0 if ok else 1)
