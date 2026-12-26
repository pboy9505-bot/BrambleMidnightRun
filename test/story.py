"""Checks the story scenes, awards and present rewards: each scene's length, captions and song, that Bramble keeps his suit
through a scene, that every award can be earned, and what 60 presents unlock. Pass a folder to also save pictures."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent; out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None; ok = True
SC = r"""()=>{const G=game,o=[],used={};G.stop=true;const run=(k,f)=>{let e=0,n=0;f(()=>e=1);const song=Object.keys(G.songs).find(a=>G.songs[a]==G.song());const lines=G.tale.lines;while(!e&&n++<3000)G.step();used[song]=(used[song]||0)+1;
 o.push({k,sec:+(n/60).toFixed(1),song,long:lines.filter(l=>l[1].length>64).map(l=>l[1]),quick:lines.filter((l,i)=>((lines[i+1]||[n])[0]-l[0])<130).map(l=>l[1]),ended:!!e})};
 G.SCENES.forEach((s,i)=>run(i+1,f=>G.cutscene(i,f)));run('intro',f=>G.tell('intro',f));run('end',f=>G.tell('end',f));
 return{scenes:o,repeats:Object.keys(used).filter(k=>used[k]>1).concat(G.LV.map(l=>l.song).filter(s=>used[s])),bars:Object.entries(G.songs).filter(([k,s])=>s.len/s.bar!=s.ch.length).map(([k,s])=>k+' '+s.len/s.bar+' '+s.ch.length)}}"""
AW = r"""()=>{const G=game,T=32,o={},n=(k,f)=>{for(let i=0;i<k;i++){G.step();if(f&&f())return true}return false},A=G.save.ach;G.god=false;const has=k=>!!A[k],zero=()=>{for(const k in A)delete A[k];G.toasts.length=0};zero();
 const fresh=lv=>{for(const k in G.K)G.K[k]=0;G.start(lv);n(140);return G.s},foe=(s,t,dx,dy=0)=>{const e={t,l:0,x:s.p.x+dx,y:12*T-26-dy,w:28,h:26,vx:0,vy:0,a:0,hp:1,x0:s.p.x+dx,y0:12*T-26-dy};s.L.ents.push(e);return e},give=(s,k)=>{s.L.ents.push({t:'pow',k,l:0,x:s.p.x,y:s.p.y-4,w:24,h:24,vx:0,vy:0,a:20});n(3)};
 let s=fresh(0);s.L.ents.length=0;for(const k of['mitt','skate','cane','kite'])give(s,k);o.suits=has('suits');
 give(s,'bell');for(let i=0;i<5;i++)G.kill(foe(s,'grump',300));o.neon=has('neon');s=fresh(0);n(20);for(let i=0;i<4;i++)G.kill(foe(s,'grump',300));o.combo=has('combo');
 for(const k of['Dasher','Dancer','Prancer','Vixen','Comet','Cupid','Donner','Blitzen'])G.join(k,s.p.x,s.p.y);o.team=has('team');
 // the suit, and the reindeer, come through a scene into the next level
 s=fresh(0);s.L.ents.length=0;give(s,'kite');G.join('Comet',s.p.x,s.p.y);const end=s=>{const tr=G.LV[s.cur].make().ents.find(e=>e.t=='tree');s.p.x=tr.x-70;s.p.y=11*T;s.L.ents.length=0;s.L.ents.push(tr);G.K.right=1;n(700,()=>!!G.tale);G.K.right=0};end(s);o.sceneAfterLevel=!!G.tale&&G.tale.end===0;n(60);G.hit.jump=1;n(3);o.mapNext=!G.tale&&G.s.mode=='map';n(600,()=>{G.hit.jump=1;return G.s.mode=='card'});n(140);o.skips=!G.tale&&G.s.cur==1;o.keepsSuit=G.s.p.suit=='kite'&&!!G.s.p.pal&&G.s.p.pal.name=='Comet';o.first=has('first');o.safe=has('safe');o.fast=has('fast');o.notBare=!has('bare');
 s=fresh(0);G.s.p.pw=0;s.L.ents.length=0;end(s);o.bare=has('bare');G.tale&&(n(60),G.hit.jump=1,n(3));
 s=fresh(0);n(20);const h0=has('safe');delete A.safe;s.L.ents.length=0;give(s,'cocoa');G.hurt();end(s);o.hitSpoilsSafe=h0&&!has('safe');n(60);G.hit.jump=1;n(3);
 for(const[lv,k]of[[5,'snow'],[11,'soot']]){s=fresh(lv);const b=s.L.ents.find(e=>e.t=='boss');b.st='wait';b.hp=.5;s.L.ents=s.L.ents.filter(e=>e==b);s.p.x=b.x+20;s.p.y=b.y-34;s.p.vy=6;n(12);o[k]=has(k)}
 s=fresh(0);const sa=s.L.ents.find(e=>e.t=='santa');s.p.x=sa.x-6;s.p.y=sa.y;n(4);o.hoho=has('hoho');
 G.save.n.coal=499;s=fresh(0);const c=s.L.ents.find(e=>e.t=='coal');s.p.x=c.x;s.p.y=c.y;n(3);o.coal=has('coal');
 s=fresh(0);s.p.x=160.6*T;s.p.y=8*T;n(40,()=>s.p.flue);G.hit.down=1;n(2);s.L.ents.filter(e=>e.t=='coal'&&e.l==1).forEach(e=>e.dead=1);n(3);o.room=has('room');
 // presents and secrets
 G.save.gifts.forEach((a,i)=>G.save.gifts[i]=i==3?[0,1,2,3]:[0,1,2,3,4]);G.save.secs={};G.LV.forEach((l,i)=>G.save.secs[i]=[...Array(l.make().secs).keys()]);G.review();o.five=has('five');o.nosy=has('nosy');o.every=has('every');o.notAll=!has('all');G.save.sc=[...Array(10).keys()];
 s=fresh(3);o.noPipYet=!s.p.pip;s.got.push(4);end(s);o.half=(G.save.open=12,G.review(),has('half'));o.all=has('all');
 n(1400,()=>G.tale&&G.tale.end===11);o.secretScene=!!G.tale&&G.tale.end===11;n(60);G.hit.jump=1;n(3);n(600,()=>{G.hit.jump=1;return G.s.mode=='card'});G.save.pip=1;n(140);o.onToFive=G.s.cur==4;o.pipJoins=!!G.s.p.pip;const p=G.s.p;p.inv=0;p.pw=0;p.pal=null;G.hurt();o.pipSaves=!p.dead;p.inv=0;G.hurt();o.onlyOnce=!!p.dead;
 G.save.sc=[...Array(10).keys()];let e=0;G.cutscene(10,()=>e=1);n(3000,()=>e);o.tale=has('tale');
 s=fresh(11);s.L.ents.length=0;end(s);o.home=has('home')&&G.tale&&G.tale.end===true;o.awardsAll=Object.keys(G.AWARDS).filter(k=>!has(k));return o}"""
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width':1100,'height':620}); er = []; g.on('pageerror', lambda e: er.append(str(e))); g.goto((root/'index.html').as_uri()); g.wait_for_timeout(400)
    r = g.evaluate(SC); print(*map(json.dumps, r['scenes']), sep='\n'); print('repeated songs', r['repeats'], 'bad bars', r['bars'])
    ok &= not r['repeats'] and not r['bars'] and all(s['ended'] and 15 <= s['sec'] <= 30 and not s['long'] and not s['quick'] for s in r['scenes'])
    if out:
        g.evaluate("document.getElementById('ov').hidden=true")
        for i in range(12):
            for t in (180, 460, 740, 1080): g.evaluate("([i,t])=>{game.stop=true;game.cutscene(i,()=>{});for(let k=0;k<t;k++)game.step();game.draw()}", [i, t]); g.screenshot(path=out/f'sc{i+1}_{t}.png')
        for t in (300, 520, 760, 1040): g.evaluate("t=>{game.tell('end',()=>{});for(let k=0;k<t;k++)game.step();game.draw()}", t); g.screenshot(path=out/f'sc13_{t}.png')
    a = g.evaluate(AW); print(a); ok &= a.pop('awardsAll') == [] and all(a.values())
    # friends: each shows up at the right number of presents, looks different, and leaves the story to Bramble
    f = g.evaluate(r"""()=>{const G=game,S=G.save,o={},n=k=>{while(k--)G.step()},T=32,cv=document.getElementById('c'),look=()=>{G.draw();const k=cv.height/360,p=G.s.p,x=(p.x-Math.max(0,G.s.cam.x)-14)*k,y=(p.y-G.s.cam.y-26)*k,d=cv.getContext('2d').getImageData(x,y,50*k,58*k).data;let h=0;for(let i=0;i<d.length;i+=4)h=(h*31+d[i]*3+d[i+1]*5+d[i+2])>>>0;return h};
      const won=(had,add)=>{S.gifts.forEach((a,i)=>S.gifts[i]=[]);for(let i=0;i<had;i++)S.gifts[1+(i/5|0)].push(i%5);G.start(0);n(140);G.toasts.length=0;for(let i=0;i<add;i++)G.s.got.push(i);G.win();const r=G.toasts.filter(t=>t.who).map(t=>t.who);G.toasts.length=0;return r.join()};
      o.at14=won(13,1)=='';o.at15=won(14,1)=='1';o.at30=won(28,3)=='2';o.at45=won(44,1)=='3';o.again=won(20,2)=='';
      S.gifts.forEach((a,i)=>S.gifts[i]=[0,1,2,3,4]);const seen=new Set();for(let w=0;w<5;w++){S.coat=w;G.start(0);n(150);G.s.p.x=300;seen.add(look())}o.allDifferent=seen.size==5;
      S.coat=4;G.cutscene(3,()=>{});n(5);o.storyBramble=G.herd()[1]=='Bramble';G.start(0);n(3);o.playsAs=G.herd()[1]=='Butterscotch';
      S.gifts.forEach((a,i)=>S.gifts[i]=[]);o.lockedFallsBack=G.herd()[1]=='Bramble';return o}"""); print('friends', f); ok &= all(f.values())
    # an old save opens, and the pages fit a phone
    g.evaluate("localStorage.setItem('bramble3',JSON.stringify({open:7,gifts:[[0,1,2,3,4],[0,1],[],[],[2],[],[],[],[],[],[],[]],best:12300,seen:1,secs:{0:[0,1]}}))"); g.reload(); g.wait_for_timeout(400)
    old = g.evaluate("[game.save.open,game.save.gifts[0].length,Object.keys(game.save.ach).sort().join(),game.toasts.length]"); print('old save', old); ok &= old == [7, 5, 'first,five,half', 0]
    for n, w, h in (('desk',1100,620),('port',390,844),('land',844,390)):
        c = b.new_context(viewport={'width':w,'height':h}, has_touch=n!='desk', is_mobile=n!='desk'); q = c.new_page(); q.on('pageerror', lambda e: er.append(str(e))); q.goto((root/'index.html').as_uri()); q.evaluate("localStorage.setItem('bramble3',JSON.stringify({open:9,done:1,gifts:Array.from({length:12},(_, i)=>i<6?[0,1,2,3,4]:[0]),best:12300,seen:1,ach:{first:1,hoho:1,neon:1}}))"); q.reload(); q.wait_for_timeout(400)
        for k in ('menu','awards','rewards','story'):
            if k != 'menu': q.click(f'[data-a={k}]')
            wide = q.evaluate("document.getElementById('ov').scrollWidth>document.getElementById('ov').clientWidth+1"); reach = k == 'menu' or q.evaluate("(()=>{const b=document.querySelector('[data-a=menu]').getBoundingClientRect(),e=document.elementFromPoint(b.x+b.width/2,b.y+b.height/2);return e&&e.dataset.a=='menu'})()"); ok &= not wide and reach
            if wide or not reach: print(n, k, 'too wide' if wide else 'Back is covered')
            if out: q.screenshot(path=out/f'{n}_{k}.png')
            if k != 'menu': q.click('[data-a=menu]')
        if out: q.evaluate("()=>{game.stop=true;document.getElementById('ov').hidden=true;document.body.classList.remove('menu');dispatchEvent(new Event('resize'));game.cutscene(4,()=>{});for(let k=0;k<700;k++)game.step();game.award('team');for(let k=0;k<30;k++)game.step();game.draw()}"); q.screenshot(path=out/f'{n}_scene.png')
        c.close()
    print('errors', er); ok &= not er; b.close()
print('ok' if ok else 'PROBLEMS'); sys.exit(0 if ok else 1)
