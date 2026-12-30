// solutions for levels, worked out by the checker, to be played in the real game
// usage: node tests/make_solutions.js [beta|main|path] [out: tests/sols.json]  (play_solutions.py and migrate_test.py play them)
const {game,fs,path}=require('./common.js');const h=fs.readFileSync(game(process.argv[2]),'utf8');
let logic=h.split('//#LOGIC-START')[1].split('//#LOGIC-END')[0];const L=new Function(logic+';return {genLevel,solveLevel,rotConns,sidesOf}')();
const out=[];
const list=[];for(const s of [3,4,7,8])for(let l=1;l<=20;l++)list.push([s,l]);for(const s of [5,6])for(let l=1;l<=40;l++)list.push([s,l]);for(const l of [1,5,10,15,20])list.push([1,l],[2,l]);
for(const [s,l] of list){
 const V=L.genLevel(s,l,{});if(V.spell)continue;   // the witch's levels are played by bot_grownups_witch.py instead
 const R=L.solveLevel(V);if(!R.ok){console.error('no solution',s,l);continue}
 const set=[];V.cells.forEach((c,k)=>{
  if(c.t==='empty'&&R.pUse[k])set.push([k,'conns',L.sidesOf(R.piece[k])]);
  else if(c.t==='rot'&&!c.chg&&R.rot[k]>=0)set.push([k,'rot',R.rot[k],c.shape==='d'?[0,1,2,3]:L.rotConns(c.shape,R.rot[k])]);
  else if(c.t==='switch'&&!c.chg&&R.sel[k]>=0)set.push([k,'sel',R.sel[k]])});
 out.push({s,l,set,rel:R.rel.map(a=>a.map(x=>x>1e8?null:x))});
}
fs.writeFileSync(process.argv[3]||path.join(__dirname,'sols.json'),JSON.stringify(out));console.log('solutions',out.length);
