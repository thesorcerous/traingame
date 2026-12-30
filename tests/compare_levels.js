// are two game files' levels the same, in every stage? (e.g. a trial main game against the main game now)
// usage: node tests/compare_levels.js A B   (each beta, main or a path)
const {game,fs}=require('./common.js');
const load=f=>{const h=fs.readFileSync(f,'utf8');const logic=h.split('//#LOGIC-START')[1].split('//#LOGIC-END')[0];return new Function(logic+';return {genLevel}')()};
const A=load(game(process.argv[2])),B=load(game(process.argv[3]||'main'));let diff=[],n=0;
const G=s=>s===0?{learn:{what:'letters',max:10,lcase:'lower',dots:false}}:{};
for(const s of [0,1,2,3,4,5,6,7,8,10,11,12])for(let l=1;l<=(s===6?60:20);l++){const a=A.genLevel(s,l,G(s)),b=B.genLevel(s,l,G(s));n++;
 if(a&&a.spell===null)delete a.spell;if(b&&b.spell===null)delete b.spell;if(JSON.stringify(a)!==JSON.stringify(b))diff.push(s+'-'+l)}
console.log('levels compared',n,'different',diff.length,diff.slice(0,10).join(' '));
