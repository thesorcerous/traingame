// shared by the Node tests: where the games are, the level code, and the ES2015 parser
const path=require('path'),fs=require('fs');
const ROOT=path.resolve(__dirname,'..');
// 'beta' (the default), 'main', or the path of any copy of the game
function game(a){return !a||a==='beta'?path.join(ROOT,'beta','index.html'):a==='main'?path.join(ROOT,'index.html'):path.resolve(a)}
// npm install acorn (or the copy that came with this computer's Node tools)
let acorn;try{acorn=require('acorn')}catch(e){acorn=require('/opt/node-tools/node_modules/acorn')}
module.exports={ROOT,game,acorn,fs,path};
