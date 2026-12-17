const {test} = require('node:test');
const assert = require('node:assert/strict');
const src = require('node:fs').readFileSync('uppgifterai.js','utf8');
const bank = JSON.parse(src.slice(src.indexOf('['),src.lastIndexOf(']')+1));

test('AI: varje följdfråga har nödvändiga data även när föregående del hoppas över', () => {
  for (const [id,del,krav,svar] of [
    ['1.46','b',[/A har tagits ut/,/barn lagts in/],'Noden B'],
    ['2.36','b',[/ruta Q/],6+3],
    ['2.48','b',[/ruta E2/,/Manhattanavstånd/],1+4],
    ['2.75','c',[/ruta D4/,/Manhattanavstånd/],3+3],
    ['4.40','b',[/4 soltimmar/,/9 tiotal/],9-(1.5*4+2)],
    ['4.81','b',[/3 länkar/,/gratis.*2 gånger/],3+2*2-5],
    ['4.83','b',[/smutsigt/,/nästan slut/,/någon är hemma/],4-5-2-1],
    ['4.84','b',[/Sex elever/,/3 hundralappar/],0.5*6-3+1],
    ['4.93','b',[/molnigt/,/inte regn/],1-2>=0?1:0],
  ]) {
    const q = bank.find(q=>q.id===id);
    const d = q.spelDelar.find(d=>d.etikett===del);
    for(const re of krav) assert.match(d.fraga,re,id+del);
    assert.equal(d.rättSvar,svar,id+del);
    assert.ok(q.spelIntro && d.s && d.självrättning,id+del);
  }
  for(const q of bank) for(const d of q.spelDelar || [])
    assert.doesNotMatch(d.fraga,/har den rutan\?|för samma mejl\?|i den situationen\?|först i kön då\?/i,q.id+d.etikett);
});
