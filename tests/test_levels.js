// every stage's levels in a game file: made, solvable by the planned track, and the code parses as ES2015
// usage: node tests/test_levels.js [beta|main|path]   (default: the test version)
const {game,acorn,fs}=require('./common.js');const FILE=game(process.argv[2]);const h=fs.readFileSync(FILE,'utf8');console.log('checking',FILE);
const all=h.match(/<script>\n\(function\(\)\{([\s\S]*)\}\)\(\);\n<\/script>/)[1];new Function(all);
acorn.parse('(function(){'+all+'})()',{ecmaVersion:2015});
const logic=h.split('//#LOGIC-START')[1].split('//#LOGIC-END')[0];
const L=new Function(logic+';return {genLevel,exitFor,rotConns,cfg,dPar}')();
const DX=[0,1,0,-1],DY=[-1,0,1,0];let bad=0,stats={};const t0=Date.now();
const runs=[];for(const s of [0,1,2,3,4,7,8])for(let l=1;l<=20;l++)runs.push([s,l]);for(const s of [5,6])for(let l=1;l<=36;l++)runs.push([s,l]);
for(const [s,l] of runs){
 const G=s===0?{learn:{what:'letters',max:10,lcase:'lower',dots:false}}:{};
 const V=L.genLevel(s,l,G);if(!V){console.log('NULL',s,l);bad++;continue}
 const at=(x,y)=>V.cells[y*V.size+x];
 V.cells.forEach(c=>{if(c.t==='empty'&&c.sol)c.conns=c.sol.slice();if(c.t==='rot'&&c.sol){c.rot=c.rotSol;c.conns=L.rotConns(c.shape,c.rot)}if(c.t==='switch'&&c.solSel!==undefined)c.sel=c.solSel});
 const gems=new Set();
 V.trains.forEach((t,i)=>{let x=t.depot.x,y=t.depot.y,ex=t.dir,ok=false;
  const vis=new Map();
  for(let k=0;k<500;k++){let nx=x+DX[ex],ny=y+DY[ex];if(nx<0||ny<0||nx>=V.size||ny>=V.size)break;let c=at(nx,ny);
   if(c.t==='station'){ok=c.train===i;break}if(c.gem)gems.add(c);
   if(c.chg){const n=vis.get(c)||0;vis.set(c,n+1);const q=c.chg.req[Math.min(n,c.chg.req.length-1)];if(c.t==='switch')c.sel=q;else c.conns=q.slice()}
   let e=L.exitFor(c,(ex+2)%4);if(e===null||e===-1)break;
   if(e===4){const q=at(c.pair.x,c.pair.y);nx=q.x;ny=q.y;e=q.open}
   x=nx;y=ny;ex=e}
  if(!ok){bad++;console.log('UNSOLVED',s,l,i)}});
 // a change piece must really be needed: leave everything in its first setting and the train must fail
 const chgs=V.cells.filter(c=>c.chg);
 if(chgs.length){chgs.forEach(c=>{if(c.t==='switch')c.sel=c.chg.req[0];else c.conns=c.chg.req[0].slice()});
  V.trains.forEach((t,i)=>{let x=t.depot.x,y=t.depot.y,ex=t.dir,ok=false;for(let k=0;k<500;k++){let nx=x+DX[ex],ny=y+DY[ex];if(nx<0||ny<0||nx>=V.size||ny>=V.size)break;const c=at(nx,ny);if(c.t==='station'){ok=c.train===i;break}let e=L.exitFor(c,(ex+2)%4);if(e===null||e===-1)break;if(e===4){const q=at(c.pair.x,c.pair.y);nx=q.x;ny=q.y;e=q.open}x=nx;y=ny;ex=e}
   if(ok&&!V.expert){bad++;console.log('change not needed',s,l)}});}
 if(s===8&&!chgs.length){bad++;console.log('no change piece',s,l)}
 if(V.expert&&gems.size!==V.gemsTotal){bad++;console.log('gems',s,l)}
 // tunnel rules
 for(const T of V.tunnels){const cs=T.cells.map(q=>at(q.x,q.y));
  if(cs.some(c=>c.gem||c.signal||c.t==='cross'||c.t==='portal')){bad++;console.log('bad tunnel content',s,l)}
  if(!V.expert&&(T.cells.length>2||cs.some(c=>c.conns[0]!==(c.conns[1]+2)%4||c.t!=='fixed'))){bad++;console.log('kid tunnel not straight',s,l)}}
 const k='S'+s;stats[k]=stats[k]||{lv:0,tun:0,tunLen:[],portals:0,sw:0,d:0,chg:0,chgKinds:{}};stats[k].d+=V.cells.filter(c=>c.shape==='d').length;stats[k].chg+=chgs.length;chgs.forEach(c=>{const t=c.t==='switch'?'points':c.shape==='s'?'straight':'curve';stats[k].chgKinds[t]=(stats[k].chgKinds[t]||0)+1});stats[k].lv++;stats[k].tun+=V.tunnels.length;V.tunnels.forEach(T=>stats[k].tunLen.push(T.cells.length));
 stats[k].portals+=V.cells.filter(c=>c.t==='portal').length/2;stats[k].sw+=V.tunnels.reduce((a,T)=>a+T.cells.filter(q=>at(q.x,q.y).t==='switch').length,0);
}
for(const k in stats){const v=stats[k];console.log(k,'levels',v.lv,'tunnels',v.tun,'lens',JSON.stringify(v.tunLen.reduce((a,x)=>(a[x]=(a[x]||0)+1,a),{})),'portalPairs',v.portals,'switchesInTunnels',v.sw,'double',v.d,'change',v.chg,JSON.stringify(v.chgKinds))}
console.log('bad',bad,'ms',Date.now()-t0);
