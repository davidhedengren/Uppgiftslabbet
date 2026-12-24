// Omgång 202: rubriker som sluter meningen.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(q=>!q.historisk)};
const alla=['uppgifter','uppgifter2','uppgiftermato1'].map(las);
const rub=q=>[...(q.s||'').matchAll(/<p class="facit-rubrik">([\s\S]*?)<\/p>/g)].map(m=>m[1]);
test('riktningen skrivs "positiv riktning åt höger", inte "höger positivt"',()=>{
  for(const B of alla) for(const q of B) for(const r of rub(q)) assert.doesNotMatch(r,/(höger|vänster|uppåt|nedåt|framåt|österut|väggen|bryggan) positivt?$/,q.id);
});
test('ingen rubrik om stigande graf är avklippt',()=>{
  for(const q of alla[2]) for(const r of rub(q)) assert.doesNotMatch(r,/sjunkande graf$/,q.id);
  for(const id of ['3.1354','3.1355','3.1366']) assert.ok(rub(alla[2].find(q=>q.id===id)).some(r=>/^Stigande graf betyder .*sjunkande betyder .*lt 0\\\)$/.test(r)),id);
});
