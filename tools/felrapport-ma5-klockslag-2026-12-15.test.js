'use strict';
// Felrapport Ma5 2.679 b (2026-12-15): ”Det går inte att skriva på formen 9:00”.
// Klocksvar rättas som klockslag (kort_text, facit ”hh.mm”), så att Kunskapsgymmets klockslagsrättning
// (textSvarRatt, sedan felrapport Ma5 2.389) godtar 9, 9:00, 09.00 och kl. 9. Samma sak i 2.679 a, 2.26 och 2.723.
// Rättningen prövas med: KG=../kunskapsgymmet DEPS=… node tools/kg-sjalvrattning-kontroll.cjs matf1 uppgiftermatf1.js
//   tools/felrapport-ma5-klockslag-2026-12-15.varianter.json 2.679 2.26 2.723
// Logg: agent/FELRAPPORTER_2026-12-15_1351.md
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const context = {window:{}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../uppgiftermatf1.js'),'utf8'),context);
const byId = new Map(context.window.BANKMATF1.map(t=>[t.id,t]));

test('klocksvaren är klockslag och stämmer med räkningen', () => {
  const u = byId.get('2.679');
  assert.deepEqual([...u.rättSvar], ['7.00', '09.00', 'måndag']);
  assert.deepEqual([...u.svarFormat], ['kort_text', 'kort_text', 'kort_text']);
  assert.equal((11+80)%12, 7); assert.equal((12+45)%24, 9); assert.equal(1000%7, 6);
  assert.match(u.spelDelar[1].s, /<strong>Svar:<\/strong> 09\.00/);
  assert.equal(byId.get('2.26').rättSvar, '11.00'); assert.equal((9+110)%12, 11);
  const w = byId.get('2.723');
  assert.equal(w.rättSvar, '00.00'); assert.equal(w.svarFormat, 'kort_text');
  assert.doesNotMatch(w.t, /Ange timtalet/);
  assert.match(w.kgInstruktion, /00\.00 och 23\.59/);
  let r = 1; for (let i = 0; i < 123; i++) r = r*7%24; assert.equal((17+r)%24, 0);
});

test('Kunskapsgymmets rättning har klockslag för facit ”hh.mm”', () => {
  const kg = path.join(__dirname, '../../kunskapsgymmet/index.html');
  if (!fs.existsSync(kg)) return;
  assert.match(fs.readFileSync(kg,'utf8'), /Klockslag: "12", "kl\. 12" och "klockan 12\.00" godtas/);
});
