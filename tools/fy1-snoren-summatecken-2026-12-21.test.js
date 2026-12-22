'use strict';
// Fy1: figur i stället för ”vertikalt plan” och inget summatecken i facit
// (agent/FY1_SNOREN_SUMMATECKEN_2026-12-21.md).
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const las = (fil, namn) => {
  const c = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'), c);
  return c.window[namn];
};
const fy1 = las('uppgifter.js', 'BANK');
const fy2 = las('uppgifter2.js', 'BANK2');
const q = (id) => fy1.find((t) => t.id === id);
const g = 9.82;
const sin = (v) => Math.sin((v * Math.PI) / 180);
const allText = (u) => JSON.stringify(u);

test('inga summatecken i fysikbankerna', () => {
  for (const [namn, bank] of [['Fy1', fy1], ['Fy2', fy2]]) {
    const med = bank.filter((u) => /\\sum|Σ/.test(allText(u))).map((u) => u.id);
    assert.equal(med.join(', '), '', `${namn} har summatecken`);
  }
});

test('inget ”vertikalt plan” i Fy1-texterna', () => {
  const med = fy1.filter((u) => /vertikal[at] plan/.test(allText(u))).map((u) => u.id);
  assert.equal(med.join(', '), '');
});

test('4.317 har figur, enkel fråga och facit som stämmer', () => {
  const u = q('4.317');
  assert.match(u.t, /<svg[^>]*role="img"/);
  assert.match(u.t, /ljuskrona med massan 72 kg/);
  assert.match(u.t, /Varje lina tål högst 500 N/);
  assert.match(u.t, /Hur liten får vinkeln \\\(\\alpha\\\) vara\?/);
  assert.doesNotMatch(u.t, /symmetriskt|horisontalplanet/);
  const vinkel = (Math.asin((72 * g) / 1000) * 180) / Math.PI;
  assert.ok(Math.abs(vinkel - u.rättSvar) < 0.005);
  assert.equal(u.svarVardesiffror, 2);
  assert.equal(u.svarEnhet, '°');
  assert.match(u.s, /F_\{\\text\{upp\}\}=F_\{\\text\{ned\}\}/);
  assert.match(u.s, /2F_s\\sin\\alpha=F_g/); // spännkraften heter F_s sedan felrapport 4.896
  assert.match(u.s, /<svg/);
  assert.match(u.s, /minst 45°/);
});

test('4.316 har figur och facit med samma svar som tidigare', () => {
  const u = q('4.316');
  assert.match(u.t, /<svg[^>]*role="img"/);
  assert.match(u.t, /boxningssäck med massan 45 kg/);
  assert.ok(Math.abs((45 * g) / (2 * sin(40)) - u.rättSvar) < 0.005);
  assert.match(u.s, /344/);
});

test('liknande uppgifter har kvar figuren och samma inledning i alla delkort', () => {
  for (const id of ['4.97', '4.236']) {
    const u = q(id);
    const intro = u.spelIntro.split('<span class="fig">')[0];
    assert.ok(u.t.startsWith(intro), id);
    for (const d of u.spelDelar) assert.ok(d.t.startsWith(u.spelIntro), `${id} ${d.etikett}`);
  }
  assert.doesNotMatch(q('4.500').t, /motsatta sidor/);
  assert.match(q('4.500').t, /två lätta snören från taket/);
});

test('jämvikt och moment skrivs utan summatecken', () => {
  assert.match(q('4.6').s, /Momentjämvikt: \\\(M_\{\\text\{moturs\}\}=M_\{\\text\{medurs\}\}\\\) kring stödet/);
  assert.match(q('4.1').s, /Lodrät jämvikt: \\\(F_\{\\text\{upp\}\}=F_\{\\text\{ned\}\}\\\) för laptopen/);
  assert.match(q('4.2').s, /F_\{\\text\{res\}\}=F_1\+F_2\+\\ldots/);
  assert.match(q('4.594').s, /krafterna längs backen tar ut varandra/);
});
