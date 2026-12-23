// Kvalitetslyft omgång 84: ledtrådarna i Ma1 frågar efter sambandet i textuppgifter.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgifterma1.js'),'utf8'))(w);const B=w.BANKMA1;
const led=x=>{const id=x.match(/^[\d.]+/)[0],e=x.slice(id.length),q=B.find(k=>k.id===id);return (e?q.spelDelar.find(d=>d.etikett.startsWith(e)):q).ledtrad||q.ledtrad;};
test('Pythagoras sats ställs inte upp i ledtråden till en textuppgift',()=>{
  for(const id of ['4.75','4.77a','4.133','4.165','4.206','4.401','4.408','4.409','4.416','4.417','4.418','4.599','7.63'])assert.doesNotMatch(led(id),/\^2/,id);
});
test('förändringsfaktorerna räknas inte ihop i ledtråden',()=>{
  for(const id of ['3.108','3.257','3.488','3.497','3.512','3.607','3.645'])assert.doesNotMatch(led(id),/\\cdot/,id);
});
test('vektorernas koordinater adderas inte i ledtråden',()=>{
  for(const id of ['4.104','4.236','4.477','4.482','4.483','4.772','4.778','4.820'])assert.doesNotMatch(led(id),/\d\s*[+-]\s*\(?-?\d/,id);
});
test('ledtrådarna är frågor och skiljer sig åt inom avsnittet',()=>{
  const ids=['4.75','4.165','4.206','4.408','4.409','4.416','4.417','4.418','4.599'];
  for(const id of ids)assert.match(led(id),/\?/,id);assert.equal(new Set(ids.map(led)).size,ids.length);
});
test('Ma4: talet i är matematik i löptext',()=>{
  const v={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgiftermato2.js'),'utf8'))(v);
  for(const id of ['4.07','4.413','4.645','4.682'])assert.doesNotMatch(JSON.stringify(v.BANKMATO2.find(q=>q.id===id)),/(?:av|talet|med|framför) i[<?.]/,id);
});
test('Ma4 4.613: kommentarerna anger rätt potens för varje punkt',()=>{
  const v={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgiftermato2.js'),'utf8'))(v);
  const a=v.BANKMATO2.find(q=>q.id==='4.613').alternativ,k=x=>a.find(o=>o.txt===x).kommentar;
  assert.match(k('C'),/80°, alltså \\\(z\^2/);assert.doesNotMatch(k('B'),/z\^2/);
});
