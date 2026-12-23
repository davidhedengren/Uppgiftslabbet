// Omgång 90: en ledtråd som visas på en deluppgift talar inte om ”varje vinkel” eller ”varje uttryck” (2026-12-23).
const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');
const {execFileSync}=require('node:child_process');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgiftermato2.js'),'utf8'))(w);

test('Ma4-delar som använder kortets ledtråd får en fråga i singular',()=>{
  for(const q of w.BANKMATO2)for(const d of q.spelDelar||[]){
    if(d.ledtrad&&d.ledtrad!==q.ledtrad)continue;
    assert.doesNotMatch(q.ledtrad,/varje (vinkel|uttryck|funktion|formel|tal|kvadrant)\b|[Vv]ilk(en|a) av (vinklarna|talen|funktionerna|uttrycken)/,q.id+d.etikett);
  }
});
test('ledtrådarna är frågor',()=>{for(const id of ['1.05','1.62','2.80','2.140','4.39'])assert.match(w.BANKMATO2.find(q=>q.id===id).ledtrad,/\?/,id);});
test('skriptet är inkört',()=>{
  const ut=execFileSync('python',['-X','utf8',path.join(__dirname,'ledtrad-for-en-del-2026-12-23.py')],{encoding:'utf8'});assert.doesNotMatch(ut,/objekt ändrade/);
});
