// every <script> in each game file must parse as plain ES2015, for older iPhones and iPads: no ?. or ??, no object spread
// usage: node tests/check_es2015.js [beta|main|path ...]   (default: both games)
const {game,acorn,fs}=require('./common.js');
const files=process.argv.length>2?process.argv.slice(2):['beta','main'];let bad=0;
for(const a of files){const f=game(a),h=fs.readFileSync(f,'utf8');const m=[...h.matchAll(/<script>([\s\S]*?)<\/script>/g)];
 let ok=true;for(const s of m){try{acorn.parse(s[1],{ecmaVersion:2015})}catch(e){ok=false;bad++;console.log(f,'FAIL',e.message)}}console.log(f,ok?'ES2015 ok':'')}
process.exit(bad?1:0);
