'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const ctx = {window:{}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgifter2.js'), 'utf8'), ctx);
const bank = new Map(ctx.window.BANK2.map(q => [q.id,q]));
const uppgift = id => bank.get(id);

function kontroll(fall) {
  const tips = new Set();
  for (const [id,värde,enhet,nivå] of fall) {
    const q = uppgift(id);
    assert.ok(q && q.självrättning && q.spel !== false, id);
    assert.equal(q.traningsniva, nivå, id);
    assert.equal(q.miniräknare, true, id);
    assert.equal(q.geogebra, false, id);
    assert.equal(q.svarEnhet, enhet, id);
    assert.ok(Math.abs(q.rättSvar-värde) < 1e-8 * Math.abs(värde), id+' '+q.rättSvar+' ≠ '+värde);
    assert.ok(q.ledtrad && !tips.has(q.ledtrad), id);
    tips.add(q.ledtrad);
    assert.match(q.s,/class="facit-svar"/,id);
    const rubriker = q.s.match(/class="facit-rubrik"/g) || [];
    assert.ok(rubriker.length >= 2, id);
    assert.equal(rubriker.length,(q.s.match(/<li>/g)||[]).length,id);
    assert.doesNotMatch(q.t,/Ange svaret i|Svara i|[Aa]nvänd g =/,id);
  }
}
module.exports = {uppgift,kontroll};
