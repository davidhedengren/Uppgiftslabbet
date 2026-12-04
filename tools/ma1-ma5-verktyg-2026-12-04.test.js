'use strict';

const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const decisions = require('../agent/verktyg-ma1-ma5-2026-12-04/beslut.json');
const banks = { Ma1: 'ma1', Ma2: 'ma2', Ma3: 'mato1', Ma4: 'mato2', Ma5: 'matf1' };

function permissions(question, part) {
  return [part.miniräknare ?? question.miniräknare, part.geogebra ?? question.geogebra];
}

for (const [course, suffix] of Object.entries(banks)) {
  test(course + ' har beslutade behörigheter på huvuduppgifter och delkort', () => {
    const context = { window: {} };
    vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifter' + suffix + '.js'), 'utf8'), context);
    const questions = new Map(Object.values(context.window).find(Array.isArray).map(q => [q.id, q]));
    for (const [id, parts] of Object.entries(decisions[course])) {
      const question = questions.get(id);
      assert.ok(question, id);
      for (const [key, expected] of Object.entries(parts)) {
        const part = key === 'huvud' ? question : question.spelDelar?.[Number(key) - 1];
        assert.ok(part, id + ' ' + key);
        assert.deepEqual(permissions(question, part), expected, id + ' ' + key);
      }
    }
    for (const question of questions.values()) {
      for (const part of question.spelDelar ?? []) {
        assert.equal(permissions(question, part)[0], question.miniräknare, question.id);
      }
    }
    const mixed = course === 'Ma1'
      ? { '1.1835': [[true, false], [true, false], [true, false]] }
      : course === 'Ma3'
        ? { '3.466': [[true, false], [true, true]], '3.470': [[true, false], [true, true]] }
        : {};
    for (const [id, expected] of Object.entries(mixed)) {
      const question = questions.get(id);
      assert.deepEqual(permissions(question, question), course === 'Ma3' ? [true, true] : [true, false], id);
      assert.deepEqual(Array.from(question.spelDelar, part => permissions(question, part)), expected, id);
    }
  });
}
