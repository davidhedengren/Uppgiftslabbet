const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const v = require('./variantnyckel.js');
const src = fs.readFileSync('uppgifterai.js','utf8');
const bank = JSON.parse(src.slice(src.indexOf('['),src.lastIndexOf(']')+1));
const kort = new Map(bank.flatMap(u=>(u.spelDelar || [u]).map(d=>[u.id+(d.etikett||''),d])));
test('AI har skilda kommentarer för alternativen på varje kort',()=>{
  for(const [id,d] of kort){
    const val=d.alternativ||[];
    assert.equal(new Set(val.map(x=>x.kommentar.trim())).size,val.length,id);
    for(const x of val) {
      assert.ok(x.kommentar.trim(),id);
      assert.doesNotMatch(x.kommentar,/Den egenskapen är densamma i båda miljöerna|De givna punkterna räcker för att avgöra klassen|Det hanterar A\*\./,id);
      if(d.s.includes('<ul><li><strong>'+x.txt+':</strong> ')) assert.ok(d.s.includes('<strong>'+x.txt+':</strong> '+x.kommentar+'</li>'),id);
    }
  }
});
test('A* uppskattar tid, energi och pengar i samma enhet som kostnaden',()=>{
  for(const [id,fraga,facit] of [['0.57b',/hastighet/,/6 minuter/],['0.59a',/energipoäng/,/minst 1 poäng/],['0.60b',/2 kr per kilometer/,/10 kr/]]){
    const d=kort.get(id);
    assert.equal(d.rättSvar,'A*');
    assert.match(d.fraga,fraga);
    assert.match(d.s,facit);
    assert.match(d.alternativ.find(x=>x.ratt).kommentar,facit);
    assert.match(bank.find(u=>u.id===id.slice(0,-1)).s,facit);
  }
  const spel=kort.get('0.61b');
  assert.equal(spel.kgFristaende,true);
  assert.match(spel.t,/schack/);
  assert.doesNotMatch(spel.t,/robot|halt/);
});
test('Hinkar skiljer möjliga talpar från tillstånd som går att nå',()=>{
  for (const [id,a,b] of [['0.47a',3,5],['0.48b',7,4]]) {
    const d=kort.get(id);
    assert.equal(d.rättSvar,(a+1)*(b+1));
    assert.match(d.fraga,/även dem som inte går att nå|plats för i tabellen/);
    const seen=new Set(), queue=[[0,0,0]];
    let goal;
    for(const [x,y,n] of queue){
      const key=x+','+y;
      if(seen.has(key))continue;
      seen.add(key);
      if(y===4 && goal===undefined)goal=n;
      const p=Math.min(x,b-y),q=Math.min(y,a-x);
      for(const [u,w] of [[a,y],[x,b],[0,y],[x,0],[x-p,y+p],[x+q,y-q]])queue.push([u,w,n+1]);
    }
    assert.equal(seen.size,2*(a+b));
    if(a===3)assert.equal(goal,kort.get('0.47b').rättSvar);
  }
});
test('Inga identiska elevkort inklusive figurer och gemensam text',()=>{
  const html=bank.flatMap(v.spelkort).map(c=>c.html);
  assert.equal(new Set(html).size,html.length);
});
