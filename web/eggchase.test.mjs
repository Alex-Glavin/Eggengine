import {readFileSync} from "node:fs";
import vm from "node:vm";
import test from "node:test";
import assert from "node:assert/strict";

const script=readFileSync(new URL("./ports/eggchase/game.js",import.meta.url),"utf8");
function rig(){
 const draw=new Proxy({}, {get:()=>()=>{}});
 const nodes=new Map();
 const elem=id=>{if(!nodes.has(id))nodes.set(id,{hidden:false,textContent:"",disabled:false,addEventListener(){},setAttribute(){},focus(){},getContext(){return draw;}});return nodes.get(id);};
 const env=vm.createContext({document:{querySelector:elem,getElementById:elem,querySelectorAll:()=>[],addEventListener(){}},requestAnimationFrame(){},Math:Object.assign(Object.create(Math),{random:()=>0.99})});
 vm.runInContext(script,env);
 return code=>vm.runInContext(code,env);
}
test("every crumb is reachable and the maze is rectangular",()=>{
 const run=rig();
 const result=run(`(() => {
  const seen=new Set([at(start.r,start.c)]),q=[[start.r,start.c]];
  for(let i=0;i<q.length;i++){const [r,c]=q[i];for(const [dr,dc] of Object.values(move)){
   const nr=r+dr,nc=c+dc,k=at(nr,nc);if(walk(nr,nc)&&!seen.has(k)){seen.add(k);q.push([nr,nc]);}
  }}
  return {widths:[...new Set(template.map(r=>r.length))],unreachable:[...pellets.keys()].filter(k=>!seen.has(k)),crumbs:pellets.size,power:[...pellets.values()].filter(v=>v==="o").length};
 })()`);
 assert.deepEqual(Array.from(result.widths),[19]);
 assert.deepEqual(Array.from(result.unreachable),[]);
 assert.ok(result.crumbs>100);
 assert.equal(result.power,4);
});
test("a wall blocks movement and eating scores a crumb",()=>{
 const run=rig();
 assert.equal(run("advance({r:1,c:1,d:'up'},'up')"),false);
 assert.equal(run("go(); tick(); player.c"),8);
 assert.equal(run("score"),10);
});
test("star crumb, patrol catch, reset, and win conditions",()=>{
 const run=rig();
 assert.equal(run("go(); ghosts=[]; player={r:1,c:2,d:'left',buffer:'left'}; tick(); power"),30);
 assert.equal(run("score"),50);
 assert.equal(run("const g={r:1,c:1,spawn:{r:7,c:8}}; collide(g); score"),250);
 assert.equal(run("power=0;grace=0;lives=1;collide(g);mode"),"lost");
 assert.equal(run("reset();go();ghosts=[];pellets=new Map([[at(11,8),'.']]);tick();mode"),"won");
});
