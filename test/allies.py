"""Checks the neon candy cane, where it is placed, Santa, and what each reindeer does."""
import pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent; ok = True
JS = r"""()=>{const G=game,T=32,K=G.K,o={};G.stop=true;G.god=false;const n=(k,f)=>{for(let i=0;i<k;i++){G.step();if(f&&f())return true}return false};
const fresh=(lv=0)=>{for(const k in K)K[k]=0;G.start(lv);n(140);const s=G.s;s.L.ents.length=0;s.p.pal=null;s.p.x=6*T;n(5);return s};
const foe=(s,t,dx,dy=0)=>{const e={t,l:0,x:s.p.x+dx,y:12*T-26-dy,w:28,h:26,vx:0,vy:0,a:0,hp:1,x0:s.p.x+dx,y0:12*T-26-dy};s.L.ents.push(e);return e};
let s=fresh();s.L.ents.push({t:'pow',k:'bell',l:0,x:s.p.x,y:s.p.y-4,w:24,h:24,vx:0,vy:0,a:20});const before=G.song();n(3);o.neonSong=G.song()==G.songs.neon&&before!=G.songs.neon;const e=foe(s,'grump',4);n(3);o.neonKills=!!e.dead&&!s.p.dead;n(620);o.songReturns=G.song()==before&&s.p.bell==0;
for(const [name,kind] of [['Dasher','ram'],['Donner','ram'],['Comet','zap'],['Blitzen','zap']]){s=fresh();s.L.ents.push({t:'deer',l:0,x:s.p.x,y:12*T-44,w:44,h:44,name,a:0,vx:0,vy:0});n(3);const j=s.p.pal&&s.p.pal.name==name,e=foe(s,kind=='zap'?'owl':'grump',150,kind=='zap'?90:0);n(160,()=>e.dead);o[name]=!!j&&!!e.dead}
for(const name of ['Prancer','Cupid']){s=fresh();G.join(name,s.p.x,s.p.y);const c={t:'coal',l:0,x:s.p.x+130,y:s.p.y-70,w:16,h:16,a:0};s.L.ents.push(c);n(60);o[name]=!!c.dead}
for(const name of ['Dancer','Vixen']){for(const k in K)K[k]=0;G.start(0);n(140);s=G.s;const z=s.L.ents.find(e=>e.t=='secret');s.L.ents.splice(0,1e9,z);s.p.x=z.x-250;s.p.y=300;G.join(name,s.p.x,s.p.y);n(90);o[name]=s.p.pal.sees==z}
s=fresh();G.join('Comet',s.p.x,s.p.y);s.p.pal.cd=999;const g=foe(s,'grump',4);n(3);o.takesTheHit=!s.p.dead&&!s.p.pal;
s=fresh();const sa={t:'santa',l:0,x:s.p.x+30,y:12*T-56,w:40,h:56,k:'kite',a:0,vx:0,vy:0};s.L.ents.push(sa);n(3);const w=s.L.ents.find(e=>e.t=='pow');o.santaGives=!!w&&w.k=='kite';K.right=1;n(120,()=>s.p.suit=='kite');K.right=0;o.santaGiftUsable=s.p.suit=='kite';
s=fresh();G.join('Cupid',s.p.x,s.p.y);s.p.x=159*T;s.p.y=300;s.L.ents.push({t:'tree',l:0,x:161*T,y:6*T,w:64,h:192,a:0});K.right=1;n(900,()=>{if((G.tale&&G.tale.t>45)||G.s.mode=='map')G.hit.jump=1;return G.s.cur==1});K.right=0;n(140);o.followsToNextLevel=!!G.s.p.pal&&G.s.p.pal.name=='Cupid';
G.god=true;const where=G.LV.map((l,i)=>{const L=l.make(),b=Object.entries(L.inb).filter(([k,v])=>v=='bell').map(([k])=>+k.split(',')[1]),end=L.ents.find(e=>e.t=='tree').x/T;return[i+1,b.map(x=>[Math.round(100*x/end)+'%',L.ents.filter(e=>e.l==0&&['grump','hog','nut','jack','yeti','bat','owl','fish'].includes(e.t)&&e.x/T>x&&e.x/T<x+60).length+' foes ahead'].join(' ')).join(', '),['santa','deer','sleigh'].filter(t=>L.ents.some(e=>e.t==t)).join('+')]});
return[o,where]}"""
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width':1100,'height':620}); er = []; g.on('pageerror', lambda e: er.append(str(e))); g.goto((root/'index.html').as_uri()); g.wait_for_timeout(300)
    o, where = g.evaluate(JS); print(o); print(*where, sep='\n'); ok = all(o.values()) and not er and all(w[1] and int(w[1].split('%')[0]) < 80 for w in where); print(er); b.close()
sys.exit(0 if ok else 1)
