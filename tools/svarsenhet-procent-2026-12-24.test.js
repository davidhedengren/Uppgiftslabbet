// Omgång 210: svar som är procenttal har enheten %, och svarsraden i facit visar samma procenttal.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const FIL={ma1:'uppgifterma1',matf1:'uppgiftermatf1',mato1:'uppgiftermato1'};
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const py=fs.readFileSync(path.join(__dirname,'svarsenhet-procent-2026-12-24.py'),'utf8').replace(/\r/g,'');
const rad=q=>[...q.s.matchAll(/Svar:<\/strong>([\s\S]*?)<\/p>/g)].map(m=>m[1].replace(/\\%/g,'%').replace(/&nbsp;|\u00a0|\\,/g,' '));
test('tabellens kort har enheterna, och facit skriver talet i procent',()=>{let n=0;
  for(const [,k,block] of py.matchAll(/^ {4}'(ma1|matf1|mato1)': \{([\s\S]*?)\},$/gm)){const B=new Map(las(FIL[k]).map(q=>[q.id,q]));
    for(const [,id,e] of block.matchAll(/'(\d+\.\d+)': '([^']+)'/g)){const q=B.get(id),har=[].concat(q.svarEnhet).map(x=>x??'-'),r=rad(q);assert.deepEqual(har,e.split(' '),id);
      har.forEach((u,i)=>{if(u!=='%')return;n++;const v=Math.abs(Number([].concat(q.rättSvar)[i])),p=[...r[i].matchAll(/(\d+(?:\{?,\}?\d+)?) ?%/g)].map(m=>Number(m[1].replace(/[{}]/g,'').replace(',','.')));
        assert.ok(p.some(x=>Math.abs(x-v)<=Math.max(.051,.005*v)),`${id} ${v} | ${r[i]}`)})}}
  assert.ok(n>100,String(n))});
test('frågor i Ma1 och Matf1 som ber om procent har enheten %',()=>{const utan=[];
  for(const f of ['uppgifterma1','uppgiftermatf1'])for(const q of las(f)){if((q.alternativ||[]).length||Array.isArray(q.rättSvar)||typeof q.rättSvar!=='number'||q.svarEnhet==='%')continue;
    const t=q.t.replace(/<[^>]+>/g,' ').trim(),r=rad(q)[0]||'';if(/(Hur många procent|i procent)[^.?]*\?$/.test(t)&&new RegExp(`(?<![\\d,])${String(q.rättSvar).replace('.',',')} ?%`).test(r))utan.push(q.id)}
  assert.deepEqual(utan,[])});
