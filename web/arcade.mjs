import {WORDS,newHangman,guessLetter,visibleWord,newCode,guessCode} from "./games.mjs";
import {projectKey,getArcadeControl} from "./vorrun.mjs";

const byId=id=>document.getElementById(id);
const letters=byId("letters"), word=byId("word"), hangState=byId("hang-state");
const guess=byId("guess"), bullState=byId("bull-state"), history=byId("attempts");
let active="hangman", hang, bulls, closed=false;

const games=["hangman","bulls"];
const cartridges={
  hangman:{number:"01",name:"Hangman",symbol:"A_",note:"Find the hidden word."},
  bulls:{number:"02",name:"Bulls & Cows",symbol:"0¹",note:"Crack the four-digit code."}
};
let playing=false;
function runGame() {
  if(closed || playing) return;
  playing=true; select(active);
  byId(active==="hangman"?"hang-title":"bulls-title").focus();
}
function select(game) {
  active=game;
  const item=cartridges[game];
  const screen=byId("cabinet-screen");
  byId("slot-no").textContent=item.number;
  byId("cart-symbol").textContent=item.symbol;
  byId("arcade-title").textContent=item.name;
  byId("cart-note").textContent=item.note;
  const cabinet=byId("cabinet");
  cabinet.dataset.cartridge=game;
  cabinet.hidden=playing&&!closed;
  byId("play-cartridge").setAttribute("aria-controls",game);
  screen.classList.remove("swap");
  void screen.offsetWidth;
  screen.classList.add("swap");
  for(const id of games) {
    byId(id).hidden=id!==game||closed||!playing;
    byId("choose-"+id).setAttribute("aria-pressed",String(id===game));
  }
}
byId("play-cartridge").addEventListener("click",runGame);
document.querySelectorAll("[data-eject]").forEach(button=>button.addEventListener("click",()=>{
  playing=false;select(active);byId("play-cartridge").focus();
}));
document.addEventListener("keydown",event=>{
  if(closed||playing||event.repeat||event.ctrlKey||event.metaKey||event.altKey) return;
  if(event.key==="ArrowLeft"||event.key==="ArrowRight"){
    event.preventDefault();
    select(event.key==="ArrowLeft"?"hangman":"bulls");
  } else if(event.key==="Enter" && (event.target===document.body || event.target.closest?.(".selectors"))){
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
  byId("choose-"+game).addEventListener("click",()=>select(game));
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
getArcadeControl(projectKey).then(result=>{
  if(result.open) return;
  closed=true;
  const notice=byId("arcade-notice");
  notice.textContent="The arcade is paused for maintenance. The original Python games are still on GitHub.";
  notice.hidden=false;
  for(const name of ["hangman","bulls"]) byId("choose-"+name).disabled=true;
  byId("play-cartridge").disabled=true;
  select(active);
});
