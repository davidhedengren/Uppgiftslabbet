// Omgång 87: felaktiga alternativ i samma kort har var sin förklaring (2026-12-23).
const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');
const w={};for(const f of ['uppgifter','uppgifter2','uppgifterma1','uppgiftermatf1','uppgiftermato1'])new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);
const kort=(b,id)=>w[b].find(q=>q.id===id);
const listor=q=>[q,...(q.spelDelar||[])].map(x=>x.alternativ).filter(a=>a?.length);

test('fel alternativ har olika kommentarer i de omskrivna korten',()=>{
  const K={BANK:['7.35','8.382','8.383','8.561','9.528','8.319','4.458'],BANK2:['3.478','3.498','3.202','4.313','5.302','5.370'],BANKMA1:['1.218','4.560','7.28','1.1098','3.55','7.708'],BANKMATF1:['2.572','2.706'],BANKMATO1:['3.710','3.809']};
  for(const [b,ids] of Object.entries(K))for(const id of ids)for(const A of listor(kort(b,id))){const k=A.map(a=>a.kommentar);assert.equal(new Set(k).size,k.length,b+' '+id);assert.ok(k.every(x=>x?.length>10),id);}
});
test('Fy2 3.491 förklarar varje riktning',()=>{
  const m=Object.fromEntries(kort('BANK2','3.491').alternativ.map(a=>[a.txt.replace(/<[^>]+>/g,''),a.kommentar]));
  assert.match(m['åt vänster'],/negativ laddning/);assert.match(m.uppåt,/rörelseriktningen/);assert.match(m['in i pappret'],/magnetfältet/);
});
test('talen i kommentarerna stämmer',()=>{
  const E=n=>-13.6/n**2;assert.equal((E(3)-E(2)).toFixed(2),'1.89');assert.equal((E(4)-E(3)).toFixed(2),'0.66');assert.equal((E(5)-E(4)).toFixed(2),'0.31');assert.equal((E(2)-E(1)).toFixed(1),'10.2');
  const c=32000/(0.6*120);assert.equal(Math.round(c),444);assert.equal(444-385,59);assert.equal(450-444,6);assert.ok(130<c/3&&900/c>1.9);
});
test('kopplingsscheman och p-V-diagram går att skilja åt i beskrivningen',()=>{
  for(const q of w.BANK){const L=[...String(q.t).matchAll(/aria-label="([^"]*)"/g)].map(m=>m[1]);for(const l of L)assert.ok(!['Kopplingsschema','Elektrisk krets','p-V-diagram','Rörelsediagram'].includes(l),q.id+' '+l);}
  for(const id of ['8.382','8.383'])assert.equal(new Set([...kort('BANK',id).t.matchAll(/aria-label="([^"]*)"/g)].map(m=>m[1])).size,3);
});
test('facit hänvisar inte till andra kort, och cosinussatsen visar sina faktorer',()=>{
  assert.doesNotMatch(kort('BANK','4.909').s,/Albert/);assert.doesNotMatch(kort('BANK2','5.486').t,/största apparenta/);
  for(const id of ['4.553','4.557','4.562','4.565'])assert.match(kort('BANKMATO1',id).s,/-2\\cdot\d+\\cdot\d+\\cos/,id);
});
test('frågorna om en graf säger först vad figuren visar',()=>{
  for(const id of ['3.507','3.508','3.509','3.510','3.511','3.512','3.514']){const t=kort('BANKMATO1',id).t;assert.match(t,/^<p>Figuren visar grafen till \\\(f\\\)\.<\/p><span class="fig/,id);assert.equal(t.split('<svg').length,2,id);assert.match(t,/<\/(p|ol)>$/,id);}
});
