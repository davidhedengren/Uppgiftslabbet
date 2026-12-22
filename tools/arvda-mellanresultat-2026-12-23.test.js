const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=(f,b)=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return (w[b].uppgifter||w[b]).filter(q=>!q.historisk)};
const B={fy1:las('uppgifter','BANK'),fy2:las('uppgifter2','BANK2'),ma1:las('uppgifterma1','BANKMA1'),matf1:las('uppgiftermatf1','BANKMATF1'),mato1:las('uppgiftermato1','BANKMATO1'),mato2:las('uppgiftermato2','BANKMATO2')};
const del=(k,id,e)=>B[k].find(q=>q.id===id).spelDelar.find(d=>String(d.etikett).startsWith(e)).s;
// Omgång 50 (2026-12-23): en del som besvaras för sig ska visa varifrån mellanresultaten kommer.
test('Delens facit räknar fram mellanresultatet innan det används',()=>{
  const k=[['fy1','3.232','d','=235'],['fy1','3.145','b',String.raw`\approx12{,}46`],['fy1','4.279','d',String.raw`\approx2{,}964`],['fy1','4.543','b',String.raw`\approx8{,}17`],['fy1','4.560','b',String.raw`\approx8{,}25`],
    ['fy1','4.610','c',String.raw`\approx5{,}841`],['fy1','4.749','c',String.raw`\approx0{,}0093`],['fy1','5.123','b','=202{,}5'],['fy1','6.104','c',String.raw`\approx4747`],['fy1','6.430','c','= 0,2365'],['fy1','3.345','b',String.raw`\approx-21{,}21`],
    ['fy1','7.45','d','=62{,}7'],['fy1','8.10','c','=1{,}52'],['fy2','4.405','b',String.raw`\approx20{,}2`],['fy2','4.405','c','=39{,}8'],['fy2','6.53','c',String.raw`\approx97{,}85`],['fy2','6.56','b',String.raw`\approx6931`],['fy2','6.56','c',String.raw`\approx6931`],
    ['ma1','4.67','b',String.raw`\approx21{,}8`],['ma1','7.25','b','=7{,}02'],['ma1','7.25','c','=7{,}02'],['ma1','7.123','b',String.raw`=13\,200`],['mato2','1.337','till',String.raw`\approx0{,}7647`]];
  for(const [b,id,e,s] of k)assert.ok(del(b,id,e).includes(s),`${b} ${id} ${e}`);
});
test('En tabell eller figur i inledningen följer med till varje del',()=>{
  const fel=[],har=s=>/<table|<svg/.test(String(s||''));
  for(const b in B)for(const q of B[b])for(const d of q.spelDelar||[]){if(d.t||!d.fraga)continue;const intro=String(q.t).split(/<ol|<br>\s*a\)|[>\s]a\)/)[0];if(har(intro)&&!har(q.spelIntro)&&!har(d.fraga))fel.push(`${b} ${q.id} ${d.etikett}`)}
  assert.deepEqual(fel,[]);
});
