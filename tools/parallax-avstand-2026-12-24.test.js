// Omgång 195: Fy2 kallar avståndet till en stjärna d när det räknas ur parallaxen, och ett kort använder ett värde på 1 pc.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgifter2.js'),'utf8'))(w);const B=Object.values(w).find(Array.isArray);
test('avståndet ur parallaxen heter d',()=>assert.deepEqual(B.filter(q=>/r=\\d?frac\{?1\}?\{?p/.test(q.s||'')).map(q=>q.id),[]));
test('5.346 och 5.347 räknar med 3,26 ljusår per parsec',()=>{
  for(const [id,p,svar] of [['5.346',.54831,'5,946'],['5.347',.07943,'41,04']]){const q=B.find(q=>q.id===id);
    assert.ok(Math.abs(q.rättSvar-3.26/p)<1e-9); assert.ok(q.s.includes(svar)); assert.doesNotMatch(q.s,/3\{,\}264/);
    assert.equal((3.26/p).toPrecision(4).replace('.',','),svar);}
});
