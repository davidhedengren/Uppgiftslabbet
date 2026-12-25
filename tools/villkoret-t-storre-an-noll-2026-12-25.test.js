// Omgång 331: ett villkor skrivs som en olikhet eller en hel mening, aldrig "villkoret t positivt".
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
test('inget facit skriver "villkoret t positivt"',()=>{
  for(const f of ['uppgifter','uppgifter2','uppgifterma1','uppgiftermatf1','uppgiftermato1','uppgiftermato2']){
    const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);
    for(const q of Object.values(w).find(Array.isArray))
      assert.doesNotMatch(JSON.stringify([q.t,q.s,q.ledtrad,q.spelDelar]),/villkoret \\\\\([a-z]\\\\\) (positiv|negativ)/i,`${f} ${q.id}`);
  }
});
