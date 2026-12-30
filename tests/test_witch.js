// every Witch's Spell level: it is made, it has room for a way round, and its planned track gets every train home
// usage: node tests/test_witch.js [beta|path]
const {game,fs}=require('./common.js');const h=fs.readFileSync(game(process.argv[2]),'utf8');
const logic=h.split('//#LOGIC-START')[1].split('//#LOGIC-END')[0];
const L=new Function(logic+';return {genLevel,exitFor,rotConns,cfg,spellOK}')();
const DX=[0,1,0,-1],DY=[-1,0,1,0];let bad=0;const st={lv:0,trains:{},sizes:{},ms:0,obs:0,cells:0,fixed:0,rot:0,gems:0};
const G={roster:[],me:null,learn:null};
for(let l=1;l<=60;l++){
 const t0=Date.now(),V=L.genLevel(13,l,G);st.ms=Math.max(st.ms,Date.now()-t0);
 if(!V){console.log('NULL',l);bad++;continue}
 st.lv++;st.trains[V.trains.length]=(st.trains[V.trains.length]||0)+1;st.sizes[V.size]=(st.sizes[V.size]||0)+1;
 if(V.spell!=='wait'){bad++;console.log('no spell',l)}
 if(!L.spellOK(V)){bad++;console.log('no way round',l)}
 st.obs+=V.cells.filter(c=>c.t==='ob').length;st.cells+=V.cells.length;st.fixed+=V.cells.filter(c=>c.t==='fixed').length;st.rot+=V.cells.filter(c=>c.t==='rot').length;st.gems+=V.gemsTotal;
 const at=(x,y)=>V.cells[y*V.size+x];
 V.cells.forEach(c=>{if(c.t==='empty'&&c.sol)c.conns=c.sol.slice();if(c.t==='rot'&&c.sol){c.rot=c.rotSol;c.conns=L.rotConns(c.shape,c.rot)}});
 V.trains.forEach((t,i)=>{let x=t.depot.x,y=t.depot.y,ex=t.dir,ok=false;
  for(let k=0;k<500;k++){const nx=x+DX[ex],ny=y+DY[ex];if(nx<0||ny<0||nx>=V.size||ny>=V.size)break;const c=at(nx,ny);
   if(c.t==='station'){ok=c.train===i;break}let e=L.exitFor(c,(ex+2)%4);if(e===null||e===-1)break;x=nx;y=ny;ex=e}
  if(!ok){bad++;console.log('UNSOLVED',l,i)}});
}
st.obsPct=(100*st.obs/st.cells).toFixed(1);console.log(JSON.stringify(st));console.log('bad',bad);
