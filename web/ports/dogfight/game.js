'use strict';
const canvas=document.querySelector('#arena'), c=canvas.getContext('2d'), start=document.querySelector('#start'), pause=document.querySelector('#pause'), state=document.querySelector('#state');
const W=1200,H=700,rad=Math.PI/180,tick=1000/90,rng=(a,b)=>a+Math.random()*(b-a),wrap=(x,max)=>(x%max+max)%max;
const short=(x,max)=>x>max/2?x-max:x<-max/2?x+max:x;
const held=new Set(),clouds=Array.from({length:12},()=>[rng(10,W-10),rng(60,H-10),rng(55,120)]);
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const scores=[0,0];
let jets, bullets, particles, phase='ready', last=0, lag=0, loop=0;
function say(text){state.textContent=text}
function newJets(){
 jets=[{x:160,y:H/2,a:0,col:'#65e6ff',hp:100,boost:100,cd:0,trail:[]},{x:W-120,y:H/2-120,a:315,col:'#ff567d',hp:100,boost:100,cd:0,trail:[],timer:110,chase:false,turn:1}]; bullets=[]; particles=[];
}
function flight(j,i,turn,boost){
 j.a=wrap(j.a+turn*(i?1.65:2.8),360); const fast=boost&&j.boost>1;
 let speed=i?2.35:fast?5:3; j.boost=Math.max(0,Math.min(100,j.boost+(fast?-.85:.25)));
 j.x=wrap(j.x+Math.cos(j.a*rad)*speed,W);j.y=wrap(j.y+Math.sin(j.a*rad)*speed,H);
 if(!reduce){j.trail.push([j.x,j.y,fast?7:4]);if(j.trail.length>24)j.trail.shift()}
 if(j.cd>0)j.cd--;
}
function shoot(j,i){
 if(j.cd)return; j.cd=i?22:9; const dx=Math.cos(j.a*rad),dy=Math.sin(j.a*rad);
 bullets.push({x:wrap(j.x+dx*22,W),y:wrap(j.y+dy*22,H),dx:dx*8,dy:dy*8,life:85,i});
}
function spark(x,y,col,n){
 if(reduce)return;
 for(let i=0;i<n;i++){const a=rng(0,Math.PI*2),v=rng(1,4);particles.push({x,y,col,dx:Math.cos(a)*v,dy:Math.sin(a)*v,life:rng(20,40)})}
}
function step(){
 const [p,e]=jets;
 flight(p,0,Number(held.has('right'))-Number(held.has('left')),held.has('boost'));
 if(held.has('fire'))shoot(p,0);
 const dx=short(p.x-e.x,W),dy=short(p.y-e.y,H),diff=wrap(Math.atan2(dy,dx)/rad-e.a+180,360)-180;
 if(--e.timer<=0){e.chase=Math.random()>=.45;e.timer=Math.floor(e.chase?rng(150,261):rng(135,271));e.turn=Math.floor(rng(-1,2))}
 if(!e.chase&&Math.random()<.015)e.turn=Math.floor(rng(-1,2));
 flight(e,1,e.chase?(Math.abs(diff)<5?0:Math.sign(diff)):e.turn,false);
 if(e.chase&&Math.abs(diff)<9&&Math.hypot(dx,dy)<380)shoot(e,1);
 bullets=bullets.filter(b=>{
   b.x=wrap(b.x+b.dx,W);b.y=wrap(b.y+b.dy,H);const j=jets[1-b.i];
   if(Math.hypot(short(b.x-j.x,W),short(b.y-j.y,H))<(b.i?16:36)){j.hp=Math.max(0,j.hp-(b.i?6:14));spark(b.x,b.y,'#ffda8d',7);return false}
   return --b.life>0;
 });
 particles=particles.filter(p=>{p.x+=p.dx;p.y+=p.dy;p.dx*=.95;p.dy*=.95;return --p.life>0});
 if(e.hp===0||p.hp===0){
   const win=e.hp===0; scores[win?0:1]++; spark(win?e.x:p.x,win?e.y:p.y,win?e.col:p.col,40);
   phase='ended'; start.textContent='New round'; start.disabled=false;pause.disabled=true; say(win?'Victory. Enemy ace down!':'Defeat. CPU ace wins this round.'); clearHeld();
 }
}
function txt(str,x,y,col='#edf9ff',size=21,align='left'){c.fillStyle=col;c.font='bold '+size+'px monospace';c.textAlign=align;c.fillText(str,x,y)}
function dot(x,y,r,col){c.beginPath();c.fillStyle=col;c.arc(x,y,r,0,Math.PI*2);c.fill()}
function bar(x,y,w,h,v,col){c.fillStyle='#152a3f';c.fillRect(x,y,w,h);c.fillStyle=col;c.fillRect(x,y,w*v/100,h);c.strokeStyle='#345673';c.strokeRect(x,y,w,h)}
function render(){
 const bg=c.createLinearGradient(0,0,0,H);bg.addColorStop(0,'#102b44');bg.addColorStop(1,'#070f22');c.fillStyle=bg;c.fillRect(0,0,W,H);
 c.strokeStyle='#7096b124';for(let x=0;x<=W;x+=60){c.beginPath();c.moveTo(x,0);c.lineTo(x,H);c.stroke()}for(let y=0;y<=H;y+=60){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke()}
 for(const [x,y,r] of clouds){c.beginPath();c.fillStyle='#2b587331';c.ellipse(x,y,r,r*.36,0,0,Math.PI*2);c.fill()}
 for(const j of jets){
  j.trail.forEach(([x,y,r],i)=>dot(x,y,Math.max(.6,r*i/24),j.col+'44'));
  if(j.hp>0){c.save();c.translate(j.x,j.y);c.rotate(j.a*rad);c.fillStyle=j.col;c.strokeStyle='#f2fcff';c.lineWidth=2;c.beginPath();c.moveTo(25,0);c.lineTo(-17,-16);c.lineTo(-9,0);c.lineTo(-17,16);c.closePath();c.fill();c.stroke();c.restore()}
 }
 for(const b of bullets)dot(b.x,b.y,3.5,'#ffe588');
 for(const p of particles)dot(p.x,p.y,Math.max(1,p.life/8),p.col);
 txt('YOU  /  '+scores[0],24,35,jets[0].col);txt('CPU '+(jets[1].chase?'ENGAGING':'CRUISING')+'  /  '+scores[1],W-24,35,jets[1].col,21,'right');
 bar(24,46,206,14,jets[0].hp,jets[0].col);bar(W-230,46,206,14,jets[1].hp,jets[1].col);bar(24,67,152,8,jets[0].boost,'#ffd16d');
 if(phase!=='running'){c.fillStyle='#091321ed';c.strokeStyle='#527795';c.fillRect(W/2-204,H/2-55,408,110);c.strokeRect(W/2-204,H/2-55,408,110);txt(phase==='paused'?'PAUSED':phase==='ended'?(jets[1].hp===0?'VICTORY':'ROUND LOST'):'SKY DUEL',W/2,H/2+12,'#dbfcff',40,'center')}
}
function frame(t){
 loop=0;if(phase!=='running'||document.hidden)return;
 if(!last)last=t;lag+=Math.min(100,t-last);last=t;
 while(lag>=tick&&phase==='running'){step();lag-=tick}
 render();if(phase==='running')loop=requestAnimationFrame(frame);
}
function clearHeld(){held.clear();document.querySelectorAll('[data-key]').forEach(b=>delete b.dataset.pressed)}
function play(){if(phase!=='paused')newJets();phase='running';start.textContent='Start round';start.disabled=true;pause.disabled=false;last=0;lag=0;say('Round in progress.');if(!loop)loop=requestAnimationFrame(frame);render()}
function stop(){if(phase!=='running')return;phase='paused';if(loop)cancelAnimationFrame(loop);loop=0;start.textContent='Resume round';start.disabled=false;pause.disabled=true;clearHeld();say('Round paused.');render()}
const keys={a:'left',arrowleft:'left',d:'right',arrowright:'right',shift:'boost',w:'boost',arrowup:'boost',' ':'fire'};
document.addEventListener('keydown',e=>{const k=e.key.toLowerCase();if(k==='p'&&!e.repeat){e.preventDefault();if(phase==='running')stop();else if(phase==='paused')play();return}if(k==='r'&&phase==='ended'){play();return}if(!keys[k]||phase!=='running')return;if(e.target.tagName==='BUTTON'&&k===' '&&e.target.id) return;e.preventDefault();held.add(keys[k]);});
document.addEventListener('keyup',e=>{const k=keys[e.key.toLowerCase()];if(k)held.delete(k)});
for(const b of document.querySelectorAll('[data-key]')){
 const release=()=>{held.delete(b.dataset.key);delete b.dataset.pressed};
 b.addEventListener('pointerdown',e=>{if(phase!=='running')return;e.preventDefault();b.setPointerCapture(e.pointerId);held.add(b.dataset.key);b.dataset.pressed='true'});
 for(const type of ['pointerup','pointercancel','lostpointercapture'])b.addEventListener(type,release);
}
start.addEventListener('click',()=>{play();canvas.setAttribute('tabindex','-1');canvas.focus()});pause.addEventListener('click',stop);
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});window.addEventListener('pagehide',stop);window.addEventListener('blur',clearHeld);newJets();render();
