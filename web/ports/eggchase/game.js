"use strict";
const template=[
 "###################",
 "#o.......#.......o#",
 "#.###.##.#.##.###.#",
 "#.................#",
 "#.##.#.#####.#.##.#",
 "#....#...#...#....#",
 "####.###...###.####",
 "#....#..G.G..#....#",
 "#.##.#.##.##.#.##.#",
 "#.................#",
 "#.###.##.#.##.###.#",
 "#o..#....P....#..o#",
 "###.#.#.###.#.#.###",
 "#.................#",
 "###################"
];
const move={up:[-1,0],down:[1,0],left:[0,-1],right:[0,1]};
const reverse={up:"down",down:"up",left:"right",right:"left"};
const keyMap={ArrowUp:"up",ArrowDown:"down",ArrowLeft:"left",ArrowRight:"right",w:"up",a:"left",s:"down",d:"right"};
const cell=32, at=(r,c)=>r+":"+c;
const walls=template.map(l=>[...l]);
const start={r:11,c:9};
const starts=[{r:7,c:8,color:"#f28aa2",d:"left"},{r:7,c:10,color:"#79ddf0",d:"right"}];
const canvas=document.querySelector("#board"),ctx=canvas.getContext("2d");
const ui=Object.fromEntries(["score","lives","left","pause","overlay","overlay-title","overlay-copy","start","status","new"].map(id=>[id,document.getElementById(id)]));
let mode="ready",pellets,player,ghosts,score,lives,power,grace,clock=0,prev=0,swipe=null;
function walk(r,c){return !!walls[r]?.[c]&&walls[r][c]!=="#";}
function resetPositions(){player={...start,d:"left",buffer:"left"};ghosts=starts.map((g,i)=>({...g,i,spawn:{r:g.r,c:g.c}}));power=0;grace=13;}
function update(){
 ui.score.textContent=String(score).padStart(5,"0");ui.lives.textContent=String(lives);ui.left.textContent=String(pellets.size);
}
function reset(){
 pellets=new Map();walls.forEach((row,r)=>row.forEach((value,c)=>{if(value==="."||value==="o")pellets.set(at(r,c),value);}));
 score=0;lives=3;resetPositions();clock=0;update();draw();
}
function setMode(next){
 mode=next;const titles={ready:["Ready to roll?","Collect all the crumbs to win.","Start game"],paused:["Paused","Your crumbs aren’t going anywhere.","Resume"],won:["Maze cleared!","Final score: "+score+".","Play again"],lost:["Out of eggs","Final score: "+score+".","Try again"]};
 if(next==="playing"){ui.overlay.hidden=true;ui.status.textContent="Collect the crumbs and watch the patrol.";}
 else {const [t,d,b]=titles[next];ui.overlay.hidden=false;ui["overlay-title"].textContent=t;ui["overlay-copy"].textContent=d;ui.start.textContent=b;ui.status.textContent=t;}
 ui.pause.disabled=!["playing","paused"].includes(next);ui.pause.textContent=next==="paused"?"Resume":"Pause";ui.pause.setAttribute("aria-pressed",String(next==="paused"));
}
function go(){
 if(mode==="won"||mode==="lost")reset();
 clock=0;setMode("playing");
}
function advance(actor,d){
 const [dr,dc]=move[d];const r=actor.r+dr,c=actor.c+dc;if(!walk(r,c))return false;
 actor.r=r;actor.c=c;actor.d=d;return true;
}
function collide(g){
 if(power>0){score+=200;Object.assign(g,g.spawn);ui.status.textContent="Patrol scrambled! +200.";return false;}
 if(grace>0)return false;
 lives--;if(lives<=0){setMode("lost");}else{resetPositions();ui.status.textContent="One egg lost. Back in the maze.";}
 return true;
}
function tick(){
 if(power>0)power--;if(grace>0)grace--;
 if(!advance(player,player.buffer))advance(player,player.d);
 const k=at(player.r,player.c),crumb=pellets.get(k);
 if(crumb){pellets.delete(k);score+=crumb==="o"?50:10;if(crumb==="o"){power=30;ui.status.textContent="Star crumb! Chase the patrol while it flashes.";}}
 if(!pellets.size){update();setMode("won");return;}
 for(const g of ghosts){
  if(g.r===player.r&&g.c===player.c){if(collide(g))break;continue;}
  let choices=Object.keys(move).filter(d=>walk(g.r+move[d][0],g.c+move[d][1]));
  if(choices.length>1)choices=choices.filter(d=>d!==reverse[g.d]);
  const dist=d=>Math.abs(g.r+move[d][0]-player.r)+Math.abs(g.c+move[d][1]-player.c);
  choices.sort((a,b)=>power?dist(b)-dist(a):dist(a)-dist(b));
  const d=choices[(Math.random()<(g.i?.26:.15)&&choices.length>1)?1:0];
  if(d)advance(g,d);
  if(g.r===player.r&&g.c===player.c&&collide(g))break;
 }
 update();
}
function egg(x,y,color,enemy=false){
 ctx.fillStyle=color;ctx.beginPath();ctx.ellipse(x,y,enemy?11:12,enemy?10:13,0,0,Math.PI*2);ctx.fill();ctx.fillStyle="#151a29";
 for(const shift of [-4,4]){ctx.beginPath();ctx.arc(x+shift,y-2,1.9,0,Math.PI*2);ctx.fill();}
 if(!enemy){ctx.strokeStyle="#151a29";ctx.lineWidth=1.5;ctx.beginPath();ctx.arc(x,y+1,4,0,Math.PI);ctx.stroke();}
 else{ctx.fillRect(x-5,y+4,10,2);}
}
function draw(){
 ctx.clearRect(0,0,canvas.width,canvas.height);ctx.fillStyle="#11182a";ctx.fillRect(0,0,canvas.width,canvas.height);
 walls.forEach((row,r)=>row.forEach((value,c)=>{
  const x=c*cell,y=r*cell;
  if(value==="#"){ctx.fillStyle="#213d5b";ctx.fillRect(x+2,y+2,28,28);ctx.strokeStyle="#416c85";ctx.strokeRect(x+4.5,y+4.5,23,23);}
  const crumb=pellets.get(at(r,c));if(crumb){ctx.fillStyle=crumb==="o"?"#a4f4d4":"#f2dd8a";ctx.beginPath();ctx.arc(x+16,y+16,crumb==="o"?6:2.4,0,2*Math.PI);ctx.fill();}
 }));
 for(const g of ghosts)egg(g.c*cell+16,g.r*cell+16,power?"#b5a8ff":g.color,true);
 egg(player.c*cell+16,player.r*cell+16,grace%2&&mode==="playing"?"#b9a76d":"#ffe382");
}
function direction(d){if(mode==="playing")player.buffer=d;}
function pause(){if(mode==="playing")setMode("paused");else if(mode==="paused")go();}
document.addEventListener("keydown",e=>{const d=keyMap[e.key]??keyMap[e.key.toLowerCase()];if(d&&mode==="playing"){e.preventDefault();direction(d);}else if(e.code==="Space"&&!e.target.closest?.("button")){e.preventDefault();pause();}});
document.querySelectorAll("[data-dir]").forEach(b=>b.addEventListener("click",()=>direction(b.dataset.dir)));
canvas.addEventListener("pointerdown",e=>{swipe={x:e.clientX,y:e.clientY};});
canvas.addEventListener("pointerup",e=>{if(!swipe)return;const x=e.clientX-swipe.x,y=e.clientY-swipe.y;swipe=null;if(Math.max(Math.abs(x),Math.abs(y))<12)return;direction(Math.abs(x)>Math.abs(y)?x<0?"left":"right":y<0?"up":"down");});
ui.start.addEventListener("click",go);ui.pause.addEventListener("click",pause);ui.new.addEventListener("click",()=>{reset();setMode("ready");ui.start.focus();});
document.addEventListener("visibilitychange",()=>{if(document.hidden&&mode==="playing")setMode("paused");});
reset();setMode("ready");
requestAnimationFrame(function animate(time){
 if(mode==="playing"){clock+=Math.min(time-(prev||time),50);while(clock>=170){clock-=170;tick();if(mode!=="playing")break;}}
 prev=time;draw();requestAnimationFrame(animate);
});
