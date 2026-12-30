// every number bonds level: three trains, right numbers on trains and stations, tricksters never right, and solvable
// usage: node tests/test_bonds.js [beta|main|path]
const {game,fs}=require('./common.js');const h=fs.readFileSync(game(process.argv[2]),'utf8');
const logic=h.split('//#LOGIC-START')[1].split('//#LOGIC-END')[0];
const L=new Function(logic+';return {genLevel,exitFor,rotConns,cfg,BOND}')();
const DX=[0,1,0,-1],DY=[-1,0,1,0];let bad=0;const st={flip:0,five:0,dec:0,lv:0,sizes:{},pairs:{},cars2:0,rot:0,gems:0,tun:0,decNear:0,decSame:0};
const t0=Date.now();
for(const dots of [false,true])for(let l=1;l<=80;l++){
 const G={learn:{what:'bonds',max:10,lcase:'lower',dots}},V=L.genLevel(12,l,G);
 if(!V){console.log('NULL',l);bad++;continue}
 st.lv++;st.sizes[V.size]=(st.sizes[V.size]||0)+1;
 const at=(x,y)=>V.cells[y*V.size+x],lab=c=>c.lab.dots!==undefined?c.lab.dots:+c.lab.t;
 if(V.trains.length!==3){bad++;console.log('trains',l,V.trains.length)}
 if(V.kind!=='learn'){bad++;console.log('kind',l)}
 const nums=V.trains.map(t=>+t.friend.badge),stations=V.cells.filter(c=>c.t==='station');
 for(const [i,t] of V.trains.entries()){const s=at(t.station.x,t.station.y);
  if(s.train!==i||lab(s)+nums[i]!==10||+s.say!==lab(s)||+t.friend.say!==nums[i]){bad++;console.log('wrong numbers',l,nums[i],lab(s),s.say)}
  if(dots&&!(s.lab.dots&&s.lab.ten)){bad++;console.log('no ten-frame',l)}
  st.pairs[Math.min(nums[i],10-nums[i])]=(st.pairs[Math.min(nums[i],10-nums[i])]||0)+1}
 const real=new Set(V.trains.map(t=>lab(at(t.station.x,t.station.y))));
 if(real.size!==3){bad++;console.log('two stations with one number',l)}
 const decs=stations.filter(c=>c.train===-1);st.dec+=decs.length;
 const want=l<=3?0:l<=10?1:2;if(decs.length!==want){console.log('tricksters',l,decs.length,'wanted',want);if(decs.length>want)bad++}
 for(const d of decs){const v=lab(d);if(real.has(v)||v<1||v>9){bad++;console.log('trickster is a real station',l,v)}
  if(nums.includes(v))st.decSame++;else if(nums.some(x=>Math.abs(10-x-v)===1))st.decNear++}
 if(new Set(decs.map(lab)).size!==decs.length){bad++;console.log('two tricksters alike',l)}
 const flip=nums.some(x=>real.has(x)&&x!==5);if(flip){st.flip++;if(l<12){bad++;console.log('flip too early',l)}}
 if(nums.includes(5)){st.five++;if(l<6){bad++;console.log('5 too early',l)}}
 st.cars2+=V.trains.filter(t=>t.cars>1).length;st.rot+=V.cells.filter(c=>c.t==='rot').length;st.gems+=V.gemsTotal;st.tun+=V.tunnels.length;
 // the planned track gets every train to its own station
 V.cells.forEach(c=>{if(c.t==='empty'&&c.sol)c.conns=c.sol.slice();if(c.t==='rot'&&c.sol){c.rot=c.rotSol;c.conns=L.rotConns(c.shape,c.rot)}});
 V.trains.forEach((t,i)=>{let x=t.depot.x,y=t.depot.y,ex=t.dir,ok=false;
  for(let k=0;k<500;k++){const nx=x+DX[ex],ny=y+DY[ex];if(nx<0||ny<0||nx>=V.size||ny>=V.size)break;const c=at(nx,ny);
   if(c.t==='station'){ok=c.train===i;break}let e=L.exitFor(c,(ex+2)%4);if(e===null||e===-1)break;x=nx;y=ny;ex=e}
  if(!ok){bad++;console.log('UNSOLVED',l,i)}});
}
console.log(JSON.stringify(st));console.log('bad',bad,'ms',Date.now()-t0);
