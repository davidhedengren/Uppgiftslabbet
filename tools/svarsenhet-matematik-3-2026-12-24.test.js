// Omgång 209: varje kort i tabellen har sin enhet, och enheten är samma som i facits svarsrad.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const FIL={ma1:'uppgifterma1',matf1:'uppgiftermatf1',mato1:'uppgiftermato1',mato2:'uppgiftermato2',fy1:'uppgifter',fy2:'uppgifter2'};
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return new Map(Object.values(w).find(Array.isArray).map(q=>[q.id,q]))};
const B=Object.fromEntries(Object.entries(FIL).map(([k,f])=>[k,las(f)]));
const py=fs.readFileSync(path.join(__dirname,'svarsenhet-matematik-3-2026-12-24.py'),'utf8').replace(/\r/g,'');
const tab=py.slice(py.indexOf('ENHET = {'),py.indexOf('G = {'));
const T=[];for(const [,kurs,block] of tab.matchAll(/^ {4}'(ma1|matf1|mato1|mato2)': \{([\s\S]*?)\},$/gm))for(const [,id,rad] of block.matchAll(/'(\d+\.\d+)': '([^']+)'/g))T.push([kurs,id,rad.split(' ')]);
const ORD={h:'h|timmar|timme',min:'min|minuter','liter/s':'liter per sekund',s:'s|sekunder'};
test('varje kort har enheterna i tabellen',()=>{assert.ok(T.length>90,String(T.length));
  for(const [k,id,e] of T){const q=B[k].get(id),har=[].concat(q.svarEnhet);assert.deepEqual(har.map(x=>x??'-'),e,`${k} ${id}`);assert.equal(har.length,[].concat(q.rättSvar).length,id)}});
test('enheten står i facits svarsrad',()=>{for(const [k,id,e] of T){const rad=[...B[k].get(id).s.matchAll(/Svar:<\/strong>([\s\S]*?)<\/p>/g)].map(m=>m[1]).join(' ').replace(/<[^>]+>|\\mathrm|\\text|[{}~]|\\[,;)(]/g,' ').replace(/\\%/g,'%').replace(/\s+/g,' ');
  for(const u of e)if(u!=='-')assert.match(rad,new RegExp(`(?<![a-zåäö])(?:${(ORD[u]||u).replace(/\//g,'\\/')})(?![a-zåäö²³])`),`${k} ${id} ${u}`)}});
test('"gånger g" läses inte som gram',()=>{for(const [k,id] of [['fy1','3.6'],['fy1','5.491'],['fy1','3.893'],['fy2','1.95']])assert.match(B[k].get(id).s,/gånger så stor som \\\(g\\\)/,id)});
