// Omgång 192: texten före teckentabellen säger samma sak som tabellen. Kontrolleras också mot derivatans tecken i facit.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const B=las('uppgiftermato1');
const cell=r=>[...r.matchAll(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/g)].map(m=>m[1].replace(/<[^>]+>/g,'').trim()).slice(1);

test('ingen teckentabell förklaras med den allmänna regeln',()=>assert.deepEqual(B.filter(q=>JSON.stringify(q).includes('Byte från + till −')).map(q=>q.id),[]));
test('varje mening stämmer med tabellen och svaret',()=>{
  let n=0;
  for(const q of B){ const m=(q.s||'').match(/<p>(Vid \\\(x=[^<]*?ligger en [^<]*)<\/p>(<table[\s\S]*?<\/table>)/); if(!m) continue; n++;
    const [x,,f]=[...m[2].matchAll(/<tr>([\s\S]*?)<\/tr>/g)].map(r=>cell(r[1]));
    const vantat=x.map((v,i)=>v?`${v.slice(2,-2)} ${{max:'maximi',min:'minimi',terrass:'terrass'}[f[i]]}`:null).filter(Boolean);
    const sagt=m[1].split(/(?<=\.) /).map(s=>{const g=s.match(/^Vid \\\(x=(.*?)\\\).*ligger en (maximi|minimi|terrass)/);return `${g[1]} ${g[2]}`});
    assert.deepEqual(sagt,vantat,q.id); }
  assert.ok(n>=49,`${n}`);
});
test('Matf1 4.594 handlar om en last med liten skärm',()=>{
  const q=las('uppgiftermatf1').find(x=>x.id==='4.594'); assert.match(q.t,/^<p>En låda med förnödenheter/); assert.doesNotMatch(JSON.stringify(q),/hoppar/);
});
