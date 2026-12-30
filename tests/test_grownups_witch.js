// the Grown-ups' witch levels (every fifth one): made, with time and room for a way round, and the planned track gets
// every train home with every gem. The other Grown-ups levels are exactly as before.
// usage: node tests/test_grownups_witch.js [game: beta|path] [how many levels, default 200] [game without the witch: main|path]
// (the main game hides the witch, so its Grown-ups levels are the ones every non-witch level must still match)
const {game,fs}=require('./common.js');
const load=f=>{const h=fs.readFileSync(f,'utf8');const logic=h.split('//#LOGIC-START')[1].split('//#LOGIC-END')[0];
 return new Function(logic+';return {genLevel,exitFor,rotConns,cfg,spellOK:typeof spellOK!=="undefined"?spellOK:null,solveLevel}')()};
const L=load(game(process.argv[2])),O=load(game(process.argv[4]||'main'));
const DX=[0,1,0,-1],DY=[-1,0,1,0];let bad=0;const st={witch:0,same:0,trains:{},len:[],ms:0,solverMs:0};
const G={roster:[],me:null,learn:null};const top=+(process.argv[3]||200);
for(let l=1;l<=top;l++){
 const t0=Date.now(),V=L.genLevel(6,l,G),ms=Date.now()-t0;
 if(!V){console.log('NULL',l);bad++;continue}
 if(l%5){const W=O.genLevel(6,l,G);if(V.spell===null)delete V.spell;if(JSON.stringify(W)!==JSON.stringify(V)){bad++;console.log('CHANGED',l)}else st.same++;continue}
 st.witch++;st.ms=Math.max(st.ms,ms);st.trains[V.trains.length]=(st.trains[V.trains.length]||0)+1;st.len.push(V.paths.map(p=>p.length).join('+'));
 if(V.spell!=='go'){bad++;console.log('no spell',l)}
 if(!L.spellOK(V)){bad++;console.log('no way round',l)}
 if(V.pirates.length||V.cells.some(c=>c.t==='portal'||c.signal||c.merge)){bad++;console.log('extra twist',l)}
 const t1=Date.now(),S=L.solveLevel(JSON.parse(JSON.stringify(V)));st.solverMs=Math.max(st.solverMs,Date.now()-t1);
 if(!S.ok&&S.sure){bad++;console.log('solver says no',l,S.why)}if(!S.ok&&!S.sure)st.unsure=(st.unsure||0)+1;   // the checker gave up (too big to search): the planned track is checked below
 const at=(x,y)=>V.cells[y*V.size+x],got=new Set();
 V.cells.forEach(c=>{if(c.t==='empty'&&c.sol)c.conns=c.sol.slice();if(c.t==='rot'&&c.sol){c.rot=c.rotSol;c.conns=L.rotConns(c.shape,c.rot)}if(c.t==='switch'&&c.solSel!==undefined)c.sel=c.solSel});
 V.trains.forEach((t,i)=>{let x=t.depot.x,y=t.depot.y,ex=t.dir,ok=false;
  for(let k=0;k<500;k++){const nx=x+DX[ex],ny=y+DY[ex];if(nx<0||ny<0||nx>=V.size||ny>=V.size)break;const c=at(nx,ny);
   if(c.t==='station'){ok=c.train===i;break}if(c.gem)got.add(c);let e=L.exitFor(c,(ex+2)%4);if(e===null||e===-1)break;x=nx;y=ny;ex=e}
  if(!ok){bad++;console.log('UNSOLVED',l,i)}});
 if(got.size!==V.gemsTotal){bad++;console.log('gems missed',l,got.size,V.gemsTotal)}
}
console.log(JSON.stringify(st));console.log('bad',bad);
