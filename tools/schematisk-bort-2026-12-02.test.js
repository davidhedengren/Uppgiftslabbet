// Felrapport Uppgiftslabbet 2026-12-02 08:29 (Ma3c 1.939): ”schematisk figur” och liknande står inte i några figurer.
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs');
test('Ordet schematisk finns inte i någon bank',()=>{
  for(const f of ['uppgifter.js','uppgifter2.js','uppgifterma1.js','uppgifterma2.js','uppgiftermatf1.js','uppgiftermato1.js','uppgiftermato2.js','uppgifterai.js'])
    assert.doesNotMatch(fs.readFileSync(f,'utf8'),/schematisk/i,f);
});
