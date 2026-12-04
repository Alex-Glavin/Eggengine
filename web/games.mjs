// Browser ports of the mechanics in Hangman.py and Dan's bulls_and_cows.py.
export const WORDS = ["apple", "arcade", "castle", "cloud", "dragon", "engine", "garden", "keyboard", "maze", "planet", "rocket", "shadow", "terminal", "window"];
export function newHangman(word) {
  if (!/^[a-z]+$/i.test(word)) throw new TypeError("A letter-only word is required.");
  return {word:word.toLowerCase(), guesses:[], misses:0, phase:"playing"};
}
export function guessLetter(state, raw) {
  const letter=String(raw).trim().toLowerCase();
  if (state.phase!=="playing" || !/^[a-z]$/.test(letter) || state.guesses.includes(letter)) return state;
  const guesses=[...state.guesses,letter], misses=state.misses+Number(!state.word.includes(letter));
  const phase=[...state.word].every(l=>guesses.includes(l))?"won":misses===6?"lost":"playing";
  return {...state,guesses,misses,phase};
}
export function visibleWord(state) {
  return [...state.word].map(l=>state.phase==="lost"||state.guesses.includes(l)?l.toUpperCase():"_");
}
const codePattern = /^[1-9][0-9]{3}$/;
export function newCode(secret) {
  if (!codePattern.test(secret)) throw new TypeError("A four-digit code is required.");
  return {secret,guesses:[],won:false};
}
export function scoreCode(secret, guess) {
  if (!codePattern.test(secret)||!codePattern.test(guess)) throw new TypeError("A four-digit code is required.");
  let bulls=0,cows=0;
  const remaining=[];
  const unmatched=[];
  for (let i=0;i<4;i++) {
    if(secret[i]===guess[i]) bulls++;
    else {remaining.push(secret[i]);unmatched.push(guess[i]);}
  }
  for(const digit of unmatched) {
    const i=remaining.indexOf(digit);
    if(i!==-1){remaining.splice(i,1);cows++;}
  }
  return {bulls,cows};
}
export function guessCode(state, guess) {
  if (state.won || !codePattern.test(guess) || state.guesses.some(g=>g.guess===guess)) return state;
  const result=scoreCode(state.secret,guess);
  return {...state,won:result.bulls===4,guesses:[...state.guesses,{guess,...result}]};
}
