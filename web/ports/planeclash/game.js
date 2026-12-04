'use strict';
const cards=[["Emirates","Legendary",98,260],["Singapore Airlines","Legendary",99,145],["Qatar Airways","Legendary",98,255],["Delta Air Lines","Legendary",94,980],["American Airlines","Legendary",92,965],["JAL Japan Airlines","Legendary",92,234],["Lufthansa","Epic",90,310],["British Airways","Epic",89,280],["United Airlines","Epic",91,950],["Air France","Epic",88,225],["ANA (All Nippon Airways)","Epic",93,215],["Cathay Pacific","Epic",90,180],["Turkish Airlines","Epic",89,380],["Qantas","Epic",87,135],["KLM Royal Dutch","Rare",84,115],["Japan Airlines","Rare",88,150],["Korean Air","Rare",86,160],["Swiss International","Rare",85,90],["Etihad Airways","Rare",86,95],["Virgin Atlantic","Rare",82,45],["Air Canada","Rare",81,200],["Ryanair","Rare",78,580],["Southwest Airlines","Rare",80,815],["easyJet","Common",74,330],["JetBlue","Common",76,290],["IndiGo","Common",77,360],["Alaska Airlines","Common",79,310],["Wizz Air","Common",71,205],["Spirit Airlines","Common",62,205],["Frontier Airlines","Common",64,140],["AirAsia","Common",73,215]];
const weight={Common:45,Rare:30,Epic:18,Legendary:7};
const labels=['Power','Fleet size','Overall'],score=[0,0,0];
const q=id=>document.querySelector('#'+id),spin=q('spin'),record=q('record'),state=q('state'),choices=[...document.querySelectorAll('[data-stat]')];
let current=null, phase='idle';
function choose(exclude){const pool=cards.filter(c=>c!==exclude),total=pool.reduce((n,c)=>n+weight[c[1]],0);let r=Math.random()*total;for(const c of pool){r-=weight[c[1]];if(r<0)return c}return pool[pool.length-1]}
function stats(c){return [c[2],c[3],Math.round((c[2]+c[3]/15)*10)/10]}
function el(tag,cls,content){const n=document.createElement(tag);n.className=cls;n.textContent=content;return n}
function card(id,c,show){
 const node=q(id);node.classList.remove('reveal');
 const head=el('span','rarity',(id==='player'?'YOUR AIRLINE':'OPPONENT AIRLINE')+' · '+c[1]);
 const title=el('h2','',c[0]), list=el('div','stats','');
 stats(c).forEach((v,i)=>list.append(el('span','',labels[i]),el('span','',show?String(v):'???')));
 node.replaceChildren(head,title,list);
}
function deal(){
 if(phase==='choose')return;
 const one=choose(),two=choose(one);current=[one,two];phase='choose';
 card('player',one,true);card('opp',two,false);spin.disabled=true;choices.forEach(b=>b.disabled=false);state.textContent='Radar locked. Choose your battle stat.';
}
function round(i){
 if(phase!=='choose')return;
 const [one,two]=current,a=stats(one)[i],b=stats(two)[i];card('opp',two,true);q('opp').classList.add('reveal');
 score[a>b?0:b>a?1:2]++;
 state.textContent=(a>b?'You win! ':b>a?'Opponent wins. ':'It’s a tie. ')+labels[i]+': '+a+' vs '+b+'.';
 record.textContent=score[0]+' wins · '+score[1]+' losses · '+score[2]+' ties';phase='result';spin.disabled=false;spin.textContent='Spin again';choices.forEach(b=>b.disabled=true);
}
spin.addEventListener('click',deal);choices.forEach(b=>b.addEventListener('click',()=>round(Number(b.dataset.stat))));
document.addEventListener('keydown',e=>{if(e.repeat)return;if(phase==='choose'&&/^[123]$/.test(e.key)){e.preventDefault();round(Number(e.key)-1)}else if(phase!=='choose'&&e.key==='Enter'&&document.activeElement.tagName!=='BUTTON'){e.preventDefault();deal()}});
