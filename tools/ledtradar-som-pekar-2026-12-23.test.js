// Omgång 82: ledtrådarna i fysiken frågar efter sambandet, och förutsättningar står före frågan.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const FY1=las('uppgifter'),FY2=las('uppgifter2'),MA3=las('uppgiftermato1'),MA4=las('uppgiftermato2');
const ren=s=>(s||'').replace(/<svg[\s\S]*?<\/svg>/g,'').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const ledtradar=q=>[[q.id,q.ledtrad],...(q.spelDelar||[]).map(d=>[q.id+d.etikett,d.ledtrad])].filter(([,h])=>h);

test('en ledtråd i fysiken ställer inte upp uträkningen',()=>{
  const tal='\\d[\\d ,.{}]*(?:\\\\cdot10\\^\\{?-?\\d+\\}?\\\\\\))?';
  const re=new RegExp('Vad (?:är|blir) (?:\\\\\\()?'+tal+'(?: ?[a-zA-ZµΩ/]+)? (?:gånger|delat (?:med|på)|plus|minus) (?:\\\\\\()?\\d');
  for(const q of [...FY1,...FY2])for(const [id,h] of ledtradar(q))assert.doesNotMatch(ren(h),re,id);
});
test('en ledtråd är aldrig bara allmän',()=>{
  for(const b of [FY1,FY2,MA3,MA4])for(const q of b)for(const [id,h] of ledtradar(q))assert.doesNotMatch(h,/Markera vad som är givet och vad som ska bestämmas/,id);
});
test('förutsättningarna står före frågan',()=>{
  for(const [bank,ord] of [[FY1,['Ingen värme går förlorad','Varje klyvning ger 200 MeV','olmassan är 235']],[FY2,['Magnituderna gäller all strålning','Elektronmassan är','Protonmassan är']]])
    for(const q of bank)for(const o of ord){const t=ren(q.t);if(!t.includes(o))continue;const efter=t.slice(t.indexOf(o));assert.match(efter,/\?|Bestäm|Beräkna|Visa|Rita|Jämför|Uppskatta|Ange|Avgör|Skriv/,q.id)}
});
test('värme heter E i Fysik 1',()=>{
  for(const q of FY1)assert.doesNotMatch(q.s||'',/Q(?:_[^=]{1,12})?\s*=\s*(?:mc|cm)\\Delta/,q.id);
});
test('inga kommentarer börjar med ordet Rätt',()=>{
  for(const b of [FY1,FY2,MA3,MA4])for(const q of b)for(const a of [...(q.alternativ||[]),...(q.spelDelar||[]).flatMap(d=>d.alternativ||[])])assert.doesNotMatch(a.kommentar||'',/^(?:<p>)?Rätt[.:,]/,q.id);
});
test('ordet i står inte inne i en formel',()=>{
  for(const b of [las('uppgifterma1'),las('uppgiftermatf1'),MA3,MA4])for(const q of b)for(const a of [...(q.alternativ||[]),...(q.spelDelar||[]).flatMap(d=>d.alternativ||[])])
    assert.doesNotMatch(a.kommentar||'',/(?:rot|börjar|axeln\\\)|axeln) \\\(i\s*[-+]\s*\d/,q.id);
});
