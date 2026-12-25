"""Plays every level with a simple bot, checks reachability, and takes screenshots."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
shots = root / 'shots'; shots.mkdir(exist_ok=True)
BOT = r"""
(lv)=>{const G=game,T=32,K=G.K,hit=G.hit;G.stop=true;G.god=true;G.falls.length=0;for(let i=0;i<PH;i++)G.step();G.start(lv);for(let i=0;i<140;i++)G.step();
let keyX=0,keyOn=0,last=0,stuck=0,maxx=0,f=0,hold=0;const log=[],press=k=>{hit[k]=1;K[k]=1};
// predict where a jump or fall ends: dir is the held direction, up starts a jump
const land=(s,dir,up)=>{const p=s.p,at=(l,x,r)=>{const c=G.at(l,x,r);return l==1&&c==' '&&r>7?G.at(0,x,r):c};let{x,y,vx,vy}=p,t=s.time,x0=x;const h=p.h;if(up)vy=-11.4-Math.abs(vx)*.16;
 for(let i=0;i<260;i++){t++;if(dir)vx+=vx*dir<-.4?dir*.26:Math.abs(vx)<3.5?dir*.17:0;vy=Math.min(vy+(vy<0?((up||p.jh||p.bo)?.42:.95):.56),10.5);
  const W=p.l==0&&s.L.winds.find(w=>x+11>w[0]*T&&x+11<w[1]*T+T);if(W){if(W[3]&&y>W[4]*T)vy=Math.max(vy-1.05,-6.5);x+=W[2]}
  const nx=x+vx,ex=vx>0?nx+21.9:nx;let w=false;for(const yy of[y,y+h-1])if(G.sol(at(p.l,Math.floor(ex/T),Math.floor(yy/T))))w=true;if(w)vx=0;else x=nx;
  const pb=y+h;y+=vy;if(vy<0){if(G.sol(at(p.l,Math.floor((x+11)/T),Math.floor(y/T)))){y=(Math.floor(y/T)+1)*T;vy=0}continue}
  const r=Math.floor((y+h)/T);if(r>=17)return null;for(const xx of[x+3,x+19]){const c=at(p.l,Math.floor(xx/T),r);if(c=='x'||c=='y'){if(G.solAt(c,t)&&G.solAt(c,t+45))return x}else if(G.sol(c)||(c=='='&&pb<=r*T+.5))return x}
  for(const e of s.L.ents)if(e.t=='sled'&&e.l==p.l){const k=.5-.5*Math.cos(t*.017+(e.ph??e.a)),sx=e.x0+e.dx*k,sy=e.y0+e.dy*k;if(x+16>sx&&x+6<sx+e.w&&pb<=sy+9&&y+h>=sy)return x}}
 return null};
for(;f<60*150;f++){const s=G.s,p=s.p,L=s.L;for(const e of L.ents)if(['bat','owl'].includes(e.t))e.dead=1;if(s.done||s.mode!='play')break;
 const tx=p.x/T;K.left=0;K.right=1;if(p.gr)hold=0;if(hold>0)hold--;else K.jump=0;
 const boss=L.ents.find(e=>e.t=='boss'&&e.st!='nap');
 if(boss){const d=boss.x+35-p.x-11;K.right=d>8?1:0;K.left=d<-8?1:0;if(boss.kind){if(p.gr&&!boss.tm){K.right=K.left=0}if(p.gr&&Math.abs(d)<150){press('jump');hold=40}}else if(p.gr&&Math.abs(d)<110){press('jump');hold=26}G.step();continue}
 const sw=L.br&&!L.sw&&tx>L.br[0]-1&&tx<L.br[1]&&p.l==0&&[0,...L.br];
 if(sw){const d=(sw[1]+.5)*T-p.x-11;K.right=d>4?1:0;K.left=d<-4?1:0;if(Math.abs(d)<8&&p.gr){press('jump');hold=30}G.step();continue}
 const ky=L.ents.find(e=>e.t=='key');if(ky&&tx>ky.x/T-1)keyOn=1;if(ky&&keyOn&&p.l==0){const foot=Math.round((p.y+p.h)/T);let gx=p.gr?ky.x+2:keyX;if(p.gr&&p.y-ky.y>125){let bestR=99;for(let y=foot-4;y<foot;y++)for(let x=(ky.x/T|0)-8;x<(ky.x/T|0)+6;x++)if(L.g[0][y]&&L.g[0][y][x]=='='&&y<bestR){bestR=y;gx=(x+1)*T+5}}
  keyX=gx;const d=gx-p.x;K.right=d>6?1:0;K.left=d<-6?1:0;if((Math.abs(d)<9||p.on=='=')&&p.gr&&!K.jump){press('jump');hold=40}G.step();continue}
 if(p.gr){const row=Math.floor((p.y+10)/T),wall=G.sol(G.at(p.l,Math.floor((p.x+32)/T),row));
  const off=land({...s,p:{...p,y:p.y-1,x:p.x+Math.max(18,p.vx*5),vy:0}},1,false);
  if(wall){press('jump');hold=30}
  else if(off===null){const a=[1,0,-1].map(d=>land(s,d,true)).find(v=>v!==null&&v>p.x+36);
   if(a!==undefined){press('jump');hold=40}else if(land({...s,p:{...p,y:p.y-1,x:p.x+12,vy:0}},1,false)===null){K.right=0;p.vx=0}}}
 else{const d=[1,0,-1].find(d=>land(s,d,false)!==null);if(d!==undefined){K.right=d>0?1:0;K.left=d<0?1:0}}
 G.step();maxx=Math.max(maxx,p.x/T);if(Math.abs(p.x-last)<.3)stuck++;else stuck=0;last=p.x;if(stuck>1500){log.push('stuck at '+tx.toFixed(1)+' row '+(p.y/T).toFixed(1)+' lane '+p.l);break}
 if(G.falls.length>4)break}
 const s=G.s;for(const k in K)K[k]=0;return{lv,done:s.done>0,sec:(f/60).toFixed(0),maxx:maxx.toFixed(1),falls:[...G.falls],gifts:s.got.length,log}}
"""
VIEW = r"""([lv,x,y,l])=>{game.stop=true;game.god=true;game.start(lv);for(let i=0;i<140;i++)game.step();const s=game.s;s.p.x=x*32;s.p.y=y*32-4;s.p.l=l;for(let i=0;i<70;i++)game.step();game.draw()}"""
RULES = r"""()=>{const G=game,T=32,K=G.K,o={};G.stop=true;G.god=false;const n=(k,f)=>{for(let i=0;i<k;i++){G.step();if(f&&f())return true}return false};
 const fresh=lv=>{for(const k in K)K[k]=0;G.start(lv);n(140);return G.s},near=(s,t)=>s.L.ents.find(e=>e.t==t);
 const foe=(s,t)=>{const e=near(s,t);s.L.ents.splice(0,1e9,e);e.x=s.p.x+60;e.y=s.p.y-4;e.vx=0;return e};
 let s=fresh(0);n(20);let e=foe(s,'grump');e.x=s.p.x+4;n(3);o.smallHitDies=!!G.s.p.dead&&G.s.lives==4;
 s=fresh(0);s.p.x=13.2*T;s.L.ents.length=0;n(5);G.hit.jump=1;K.jump=1;n(40);K.jump=0;const c=near(s,'pow');if(c){c.x=s.p.x;c.y=s.p.y-4}n(40);o.cocoaGrows=G.s.p.pw==1&&G.s.p.h==30;
 s.p.x=12.2*T;n(30);G.hit.jump=1;K.jump=1;n(30);K.jump=0;o.bigSmashes=s.L.g[0][8][12]==' ';
 s=fresh(0);n(20);e=foe(s,'hog');s.p.y=e.y-60;s.p.x=e.x;n(40,()=>e.ball);o.hogCurls=!!e.ball;n(12);s.p.x=e.x-60;s.p.vy=0;K.right=1;n(60,()=>e.vx>5);K.right=0;o.hogKicks=e.vx>5;
 for(const [lv,x,y] of [[0,80.6,8],[2,39.6,8]]){s=fresh(lv);s.p.x=x*T;s.p.y=y*T;n(40,()=>s.p.flue);G.hit.down=1;n(2);const a=s.p.l==1;s.p.x=(lv?32.6:109.6)*T;s.p.y=8.5*T;n(40,()=>s.p.flue);G.hit.down=1;n(2);o['chimney'+lv]=a&&s.p.l==0;n(80,()=>s.p.gr);o['chimneyOut'+lv]=!s.p.dead&&!!s.p.gr}
 s=fresh(0);s.p.x=80.6*T;s.p.y=8*T;n(40,()=>s.p.flue);G.hit.down=1;n(2);const c0=G.s.clock,in0=s.p.l==1&&s.L.bt>700;n(300);const paused=G.s.clock==c0;n(700,()=>s.p.l==0);n(80,()=>s.p.gr);o.roomTimesOut=in0&&paused&&s.p.l==0&&!s.p.dead&&s.p.x>115*T;
 s=fresh(0);s.p.x=80.6*T;s.p.y=8*T;n(40,()=>s.p.flue);G.hit.down=1;n(2);const lv0=G.s.lives;s.L.ents.filter(e=>e.t=='coal'&&e.l==1&&e.x>95*T&&e.x<112*T).forEach(e=>e.dead=1);n(3);o.roomPerfect=G.s.lives==lv0+1;n(200,()=>s.p.l==0);o.roomSealed=s.p.l==0&&s.L.ents.some(e=>e.t=='flue'&&e.used);
 // can a decent player clear a room in time? sweep it with simple left/right runs and jumps
 s=fresh(0);s.p.x=80.6*T;s.p.y=8*T;n(40,()=>s.p.flue);G.hit.down=1;n(2);const got0=()=>s.L.ents.filter(e=>e.t=='coal'&&e.l==1&&e.x>95*T&&e.x<112*T);let best=99;
 n(900,()=>{const p=s.p,cs=got0();best=Math.min(best,cs.length);if(s.L.full||p.l==0||!cs.length)return s.L.full||p.l==0;const c=cs.reduce((a,e)=>{const d=Math.abs(e.x-p.x)+Math.max(0,p.y-e.y)*.6;return d<a[0]?[d,e]:a},[1e9])[1],dx=c.x+8-p.x-11;K.right=dx>5?1:0;K.left=dx<-5?1:0;K.run=Math.abs(dx)>70?1:0;const up=cs.some(e=>e.y+16<p.y&&Math.abs(e.x+8-p.x-11-p.vx*12)<40);if(p.gr&&up){G.hit.jump=1;K.jump=1}else if(!up)K.jump=0;return false});K.right=K.left=K.run=K.jump=0;console.log('coal left',best);o.roomClearable=!!s.L.full;o.roomSpare=(s.L.bt/60).toFixed(1);
 for(const [k,want] of [['cocoa',0],['mitt',0],['bell',1000],['dust',1000]]){s=fresh(0);n(20);s.L.ents.length=0;const sc=G.s.score;s.L.ents.push({t:'pow',k,l:0,x:s.p.x,y:s.p.y-4,w:24,h:24,vx:0,vy:0,a:20});n(5);o['points_'+k]=G.s.score-sc==want&&(want||s.p.pw>0)}
 for(const lv of [0,1,4,5,6,9,11]){s=fresh(lv);const L=s.L,[a,z]=L.hills[0];let d;for(let y=0;y<14;y++)L.g[0][y].forEach((c,x)=>{if(c=='H')d=[x,y]});L.ents.length=0;s.p.x=d[0]*T+5;s.p.y=(d[1]-2)*T;const up=n(120,()=>s.p.l==1&&s.p.gr);K.right=1;const off=n(600,()=>s.p.l==0&&s.p.gr);K.right=0;o['hill'+(lv+1)]=up&&off&&!s.p.dead}
 s=fresh(6);const pr=near(s,'press');s.p.x=pr.x+16;s.p.y=11*T;s.L.ents.splice(0,1e9,pr);n(200,()=>s.p.dead);o.pressHurts=!!s.p.dead;
 s=fresh(0);s.p.x=159*T;s.p.y=300;K.right=1;const sc=G.s.score;n(500,()=>G.s.cur==1);K.right=0;o.nextLevel=G.s.cur==1&&G.s.score>sc+5000;
 G.god=true;return o}"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1100,'height':620})
    errs = []; pg.on('console', lambda m: print(m.text)); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto((root/'index.html').as_uri(), wait_until='load'); pg.wait_for_timeout(1500)
    pg.screenshot(path=shots/'title.png')
    ok = True
    for lv in range(12):
        r = pg.evaluate(BOT.replace('PH', str(lv*37)), lv); print(json.dumps(r)); ok &= r['done']
    songs = pg.evaluate("Object.entries(game.songs).map(([k,s])=>[k,s.len,s.bar,s.len/s.bar,s.ch.length])"); print(songs)
    ok &= all(s[3] == s[4] for s in songs)
    for n, v in {'pond':[1,46,11,0],'crystal':[3,46,11,0],'crystal2':[3,93,11,0],'bliz':[5,27,11,0],'bliz_up':[5,62,11,0],'snowboss':[5,163,11,0],'music':[7,36,11,0],'music2':[7,82,11,0],'chase':[8,30,8,0],'aurora':[9,13,11,0],'cellar':[10,20,11,0],'cellar2':[10,75,11,0]}.items():
        pg.evaluate(VIEW, v); pg.screenshot(path=shots/f'{n}.png')
    rules = pg.evaluate(RULES); print(rules); ok &= all(v for v in rules.values())
    pg.evaluate("()=>{const G=game;G.god=true;G.start(0);for(let i=0;i<140;i++)G.step();const p=G.s.p;p.x=80.6*32;p.y=8*32;for(let i=0;i<40&&!p.flue;i++)G.step();G.hit.down=1;for(let i=0;i<150;i++)G.step();G.draw()}"); pg.screenshot(path=shots/'bonus.png')
    for t in (120, 360, 560, 700, 830, 1040):
        pg.evaluate("t=>{game.stop=true;game.tell('intro',()=>{});for(let i=0;i<t;i++)game.step();game.draw()}", t); pg.screenshot(path=shots/f'story{t}.png')
    for t in (150, 330, 600):
        pg.evaluate("t=>{game.stop=true;game.tell('end',()=>{});for(let i=0;i<t;i++)game.step();game.draw()}", t); pg.screenshot(path=shots/f'end{t}.png')
    pg.evaluate("()=>{game.start(6);for(let i=0;i<20;i++)game.step();game.draw()}"); pg.screenshot(path=shots/'card.png')
    m = b.new_page(viewport={'width':390,'height':800}, has_touch=True, is_mobile=True); m.on('pageerror', lambda e: errs.append(str(e)))
    m.goto((root/'index.html').as_uri()); m.wait_for_timeout(1000); m.screenshot(path=shots/'phone_menu.png')
    m.evaluate(VIEW, [0,12,11,0]); m.screenshot(path=shots/'phone_play.png')
    print('errors', errs); b.close(); sys.exit(0 if ok and not errs else 1)
