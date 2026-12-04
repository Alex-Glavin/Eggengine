import {WORDS,newHangman,guessLetter,visibleWord,newCode,guessCode} from "./games.mjs";
import {projectKey,getArcadeControl} from "./vorrun.mjs";

const byId=id=>document.getElementById(id);
const letters=byId("letters"), word=byId("word"), hangState=byId("hang-state");
const guess=byId("guess"), bullState=byId("bull-state"), history=byId("attempts");
let active="hangman", hang, bulls, closed=false;


const cartridges=[
  {id:"hangman",name:"Hangman",symbol:"A_",note:"Find the hidden word."},
  {id:"bulls",name:"Bulls & Cows",symbol:"0¹",note:"Crack the four-digit code."},
  {id:"blob",name:"Blob Gamble",symbol:"◆",note:"Take a chance on the next blob.",path:"blob"},
  {id:"maze",name:"Maze",symbol:"▦",note:"Find a route through the maze.",path:"maze"},
  {id:"pixelquest",name:"PixelQuest",symbol:"✹",note:"Step into Dan’s pixel adventure.",path:"pixelquest"},
  {id:"dogfight",name:"Dogfight",symbol:"◄",note:"Take control and stay airborne.",path:"dogfight"},
  {id:"planeclash",name:"PlaneClash",symbol:"▲",note:"Ben’s arcade flight game.",path:"planeclash"},
  {id:"eggchase",name:"Egg Chase",symbol:"●",note:"Eat every crumb and escape the yolk patrol.",path:"eggchase"},
];
const gameButtons=new Map();
const port=byId("port-console"), portContainer=byId("port-container");
let playing=false;
function number(value){return String(value).padStart(2,"0");}
function move(delta) {
  const index=cartridges.findIndex(item=>item.id===active);
  select(cartridges[(index+delta+cartridges.length)%cartridges.length].id,delta);
}
function runGame() {
  if(closed || playing) return;
  const item=cartridges.find(entry=>entry.id===active);
  playing=true;select(active);
  byId(item.path?"port-title":active==="hangman"?"hang-title":"bulls-title").focus();
}
function select(game,direction=0) {
  active=game;
  const index=cartridges.findIndex(item=>item.id===game);
  const item=cartridges[index];
  const screen=byId("cabinet-screen");
  byId("slot-no").textContent=number(index+1);
  byId("cart-symbol").textContent=item.symbol;
  byId("arcade-title").textContent=item.name;
  byId("cart-note").textContent=item.note;
  const cabinet=byId("cabinet");
  cabinet.dataset.cartridge=game;
  if(direction) cabinet.dataset.stick=direction<0?"left":"right";
  cabinet.hidden=playing&&!closed;
  byId("play-cartridge").setAttribute("aria-controls",item.path?"port-console":game);
  screen.classList.remove("swap");
  void screen.offsetWidth;
  screen.classList.add("swap");
  for(const [id,button] of gameButtons) button.setAttribute("aria-pressed",String(id===game));
  for(const id of ["hangman","bulls"]) byId(id).hidden=id!==game||closed||!playing;
  const showPort=playing&&!closed&&!!item.path;
  port.hidden=!showPort;
  if(!showPort) portContainer.replaceChildren();
  else if(!portContainer.firstChild) {
    const url="./ports/"+item.path+"/index.html";
    byId("port-title").textContent=item.name;
    byId("port-credit").textContent="CARTRIDGE "+number(index+1);
    byId("port-direct").href=url;
    const iframe=document.createElement("iframe");
    iframe.title=item.name+" game";
    iframe.setAttribute("sandbox","allow-scripts");
    iframe.src=url;
    portContainer.append(iframe);
  }
}
byId("slot-total").textContent="01–"+number(cartridges.length);
for(const [index,item] of cartridges.entries()){
  const button=document.createElement("button");
  button.type="button";
  button.id="choose-"+item.id;
  const label=document.createElement("span");
  label.textContent=number(index+1);
  button.append(label,document.createTextNode(item.name));
  button.addEventListener("click",()=>select(item.id,index<cartridges.findIndex(entry=>entry.id===active)?-1:1));
  gameButtons.set(item.id,button);
  byId("cartridge-list").append(button);
}
byId("previous-cartridge").addEventListener("click",()=>move(-1));
byId("next-cartridge").addEventListener("click",()=>move(1));
byId("play-cartridge").addEventListener("click",runGame);
document.querySelectorAll("[data-eject]").forEach(button=>button.addEventListener("click",()=>{
  playing=false;select(active);byId("play-cartridge").focus();
}));
document.addEventListener("keydown",event=>{
  if(closed||playing||event.repeat||event.ctrlKey||event.metaKey||event.altKey) return;
  if(event.key==="ArrowLeft"||event.key==="ArrowRight"){
    event.preventDefault();move(event.key==="ArrowLeft"?-1:1);
  } else if(event.key==="Enter" && event.target===document.body){
    event.preventDefault();runGame();
  }
});
function paintHang() {
  const visible=visibleWord(hang);
  word.textContent=visible.join(" ");
  word.setAttribute("aria-label",visible.map(l=>l==="_"?"blank":l).join(" "));
  for(const b of letters.children) b.disabled=hang.phase!=="playing"||hang.guesses.includes(b.dataset.letter);
  hangState.textContent=hang.phase==="won"?"You found the word!":hang.phase==="lost"?"Out of guesses. The word was "+hang.word+".":(6-hang.misses)+" guesses left";
}
function paintBulls() {
  history.replaceChildren(...bulls.guesses.map(({guess,bulls,cows})=>{
    const li=document.createElement("li"), value=document.createElement("strong");
    value.textContent=guess;
    li.append(value,document.createTextNode(" · "+bulls+" bulls · "+cows+" cows"));
    return li;
  }));
  for(const field of byId("guess-form").elements) field.disabled=bulls.won;
  bullState.textContent=bulls.won?"Code cracked in "+bulls.guesses.length+" "+(bulls.guesses.length===1?"guess":"guesses")+".":bulls.guesses.length?bulls.guesses.length+" guesses so far":"Enter a number from 1000 to 9999.";
}
function reset(game){
  if(game==="hangman"){
    const candidates=WORDS.filter(w=>w!==hang?.word);
    hang=newHangman(candidates[Math.floor(Math.random()*candidates.length)]);
    paintHang();
  } else {
    const previous=bulls?.secret;
    let next=String(1000+Math.floor(Math.random()*9000));
    if(next===previous) next=String(1000+(Number(next)-999)%9000);
    bulls=newCode(next);guess.value="";paintBulls();
  }
}
function playLetter(letter) {if(closed) return;hang=guessLetter(hang,letter);paintHang();}
for (const letter of "abcdefghijklmnopqrstuvwxyz") {
  const b=document.createElement("button");b.type="button";b.textContent=letter.toUpperCase();b.dataset.letter=letter;
  b.addEventListener("click",()=>playLetter(letter));letters.append(b);
}
document.addEventListener("keydown",event=>{
  if (closed||!playing||active!=="hangman"||event.ctrlKey||event.metaKey||event.altKey||event.repeat||event.target.closest?.("input,textarea,select,[contenteditable]")) return;
  if (/^[a-z]$/i.test(event.key)) playLetter(event.key);
});
for(const game of ["hangman","bulls"]) {
  document.querySelector('[data-reset="'+game+'"]').addEventListener("click",()=>reset(game));
  reset(game);
}
byId("guess-form").addEventListener("submit",event=>{
  event.preventDefault();
  if(closed)return;
  const value=guess.value.trim(), before=bulls; bulls=guessCode(bulls,value);
  if(bulls===before){bullState.textContent=bulls.guesses.some(g=>g.guess===value)?"You already tried that number.":"Enter a number from 1000 to 9999.";return;}
  guess.value="";paintBulls();
  if(!bulls.won)guess.focus();
});
select(active);
getArcadeControl(projectKey).then(result=>{
  if(result.open) return;
  closed=true;
  const notice=byId("arcade-notice");
  notice.textContent="The arcade is paused for maintenance. The original Python games are still on GitHub.";
  notice.hidden=false;
  for(const button of [...gameButtons.values(),byId("previous-cartridge"),byId("next-cartridge")]) button.disabled=true;
  byId("play-cartridge").disabled=true;
  select(active);
});
