import test from "node:test";
import assert from "node:assert/strict";
import {newHangman,guessLetter,visibleWord,newCode,scoreCode,guessCode} from "./games.mjs";
import {getArcadeControl} from "./vorrun.mjs";
test("Hangman wins on the winning letter, without another turn",()=>{
 let game=newHangman("egg"); game=guessLetter(game,"E");game=guessLetter(game,"g");
 assert.equal(game.phase,"won");assert.deepEqual(visibleWord(game),["E","G","G"]);
 assert.equal(guessLetter(game,"z"),game);
});
test("Hangman handles invalid, duplicate and six wrong letters",()=>{
 let game=newHangman("egg");game=guessLetter(game,"a");
 assert.equal(guessLetter(game,"A"),game);assert.equal(guessLetter(game,"zz"),game);
 for(const l of "bcdfh")game=guessLetter(game,l);
 assert.equal(game.phase,"lost");assert.equal(game.misses,6);assert.deepEqual(visibleWord(game),["E","G","G"]);
});
test("Bulls & Cows scores misplaced digits without counting a repeat twice",()=>{
 assert.deepEqual(scoreCode("1123","1111"),{bulls:2,cows:0});
 assert.deepEqual(scoreCode("1123","3211"),{bulls:0,cows:4});
 assert.deepEqual(scoreCode("1234","1288"),{bulls:2,cows:0});
});
test("Bulls & Cows keeps valid unique attempts and stops on victory",()=>{
 let game=newCode("1234");assert.equal(guessCode(game,"0123"),game);
 game=guessCode(game,"1324");assert.equal(guessCode(game,"1324"),game);
 game=guessCode(game,"1234");assert.equal(game.won,true);assert.equal(game.guesses.length,2);
 assert.equal(guessCode(game,"9999"),game);
});
test("Vorrun sends nothing until a valid public key is configured",async()=>{
 const request=()=>{throw new Error("should not fetch");};
 assert.deepEqual(await getArcadeControl("",request),{configured:false,open:true});
});
test("Only a deliberate Boolean false pauses the arcade; failures remain playable",async()=>{
 const key="tu_"+"a".repeat(32);
 const fake=(value)=>async(url,options)=>{
  assert.equal(String(url),"https://vorrun.com/api/v1/controls?projectKey="+key);
  assert.equal(options.credentials,"omit");
  return {ok:true,json:async()=>({values:{eggengine_arcade_open:value}})};
 };
 assert.deepEqual(await getArcadeControl(key,fake(false)),{configured:true,open:false});
 assert.deepEqual(await getArcadeControl(key,fake("false")),{configured:true,open:true});
 assert.deepEqual(await getArcadeControl(key,async()=>{throw Error("offline")}),{configured:true,open:true});
});
