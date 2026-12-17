'use strict';
const assert = require('node:assert/strict');

// AI har både delkort och hela uppgifter (4.96–4.111). Ett ensamt delkort
// kräver visaSomDelkort i Kunskapsgymmets expandGameTask.
function elevkort(u) {
  if (u.spelDelning === 'deluppgifter') {
    assert.ok(Array.isArray(u.spelDelar) && u.spelDelar.length > 0, u.id);
    assert.equal(u.visaSomDelkort === true, u.spelDelar.length === 1, u.id);
    return u.spelDelar;
  }
  assert.equal(u.spelDelning, undefined, u.id);
  assert.equal(u.spelDelar, undefined, u.id);
  assert.notEqual(u.svarstyp, 'flera_delar', u.id);
  return [u];
}

module.exports = { elevkort };
