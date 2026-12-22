'use strict';
// Spännkraften heter F_s (F med index s) i Fy1 och Fy2, och repet i 4.896 är vågrätt
// (felrapport Fy1 4.896, agent/FY_SPANNKRAFT_FS_2026-12-21.md).
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const rot = path.join(__dirname, '..');
const las = (fil, namn) => {
  const c = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(rot, fil), 'utf8'), c);
  return c.window[namn];
};
const fy1 = las('uppgifter.js', 'BANK');
const fy2 = las('uppgifter2.js', 'BANK2');
const skript = fs.readFileSync(path.join(__dirname, 'fy-spannkraft-fs-2026-12-21.py'), 'utf8');
const lista = (namn) => skript.match(new RegExp(`^${namn} = """([\\s\\S]*?)"""`, 'm'))[1].trim().split(/\s+/);
const FY1_S = lista('FY1_S');

const strangar = (u) => {
  const ut = [];
  (function walk(o) {
    if (typeof o === 'string') ut.push(o);
    else if (o && typeof o === 'object') Object.values(o).forEach(walk);
  })(u);
  return ut;
};
const formler = (s) => [...s.replace(/<svg[\s\S]*?<\/svg>/g, '').matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)]
  .map((m) => (m[1] ?? m[2]).replace(/\\(?:text|mathrm)\s*\{[^{}]*\}/g, ''));
const figurtexter = (s) => [...s.matchAll(/<text[^>]*>([\s\S]*?)<\/text>/g)].map((m) => m[1].replace(/<[^>]+>/g, ''));

test('spännkraften heter inte längre S i formlerna', () => {
  const kvar = [];
  for (const id of FY1_S) {
    const u = fy1.find((x) => x.id === id);
    for (const f of strangar(u).flatMap(formler)) {
      if (/(?<![A-Za-z\\_{^])S(?:_\{?\d\}?)?(?![A-Za-z])/.test(f)) kvar.push(`${id}: ${f.slice(0, 40)}`);
    }
  }
  assert.equal(kvar.join('\n'), '');
});

test('figurerna skriver spännkraften F med index s', () => {
  const kvar = [];
  for (const id of FY1_S) {
    const u = fy1.find((x) => x.id === id);
    for (const t of strangar(u).flatMap(figurtexter)) {
      if (/^S[₁₂₃12]?(\s*[=·].*)?$/.test(t) && id !== '4.135') kvar.push(`${id}: ${t}`);
    }
  }
  assert.equal(kvar.join('\n'), '');
  const u52 = fy1.find((x) => x.id === '4.52');
  assert.match(u52.t, /F<tspan baseline-shift="sub" font-size="\d+">s1<\/tspan>/);
});

test('magnetens sydpol i 4.135 är kvar som S', () => {
  const u = fy1.find((x) => x.id === '4.135');
  assert.deepEqual(figurtexter(u.t).join(','), 'snöre,N,S,magnet,järnkula');
  assert.ok(figurtexter(u.s).includes('Fs'));
  assert.doesNotMatch(u.s, />snöre<\/tspan>/);
});

test('de gamla namnen på spännkraften är borta', () => {
  const namn = /F_\{?\\(?:text|mathrm)\{(?:rep|lina|vajer|tråd|snöre)\}|\\Delta T|T_\{\\text\{hiss\}\}|F_S(?![a-z])/;
  const ids = ['4.1155', '4.1308', '4.1151', '4.1421', '6.470', '6.316', '6.324', '6.478', '4.244', '5.78',
    '6.476', '6.512', '4.636', '4.637', '4.640'];
  for (const id of ids) {
    const u = fy1.find((x) => x.id === id);
    assert.doesNotMatch(JSON.stringify(u).replace(/\\\\/g, '\\'), namn, id);
  }
  const u505 = fy2.find((x) => x.id === '2.505');
  assert.match(u505.s, /F_s=mg\+/);
});

test('rottecken och bråk med F_s har klamrar (Fy2 vågor)', () => {
  for (const [namn, bank] of [['Fy1', fy1], ['Fy2', fy2]]) {
    const fel = bank.filter((u) => /\\sqrt F_s|\\d?frac F_s/.test(JSON.stringify(u).replace(/\\\\/g, '\\')));
    assert.equal(fel.map((u) => u.id).join(','), '', namn);
  }
  assert.match(fy2.find((x) => x.id === '2.404').s, /\\sqrt\{\\dfrac\{F_s\}\{\\mu\}\}/);
});

test('komposanterna i 4.1112 och 4.1144 heter fortfarande F_y och F_x', () => {
  assert.match(fy1.find((x) => x.id === '4.1112').s, /F_y=F_s\\sin\\alpha/);
  assert.match(fy1.find((x) => x.id === '4.1144').s, /F_x=F_s\\cos\\alpha/);
});

test('4.896: repet till Elsa är vågrätt', () => {
  const u = fy1.find((x) => x.id === '4.896');
  assert.doesNotMatch(u.t, /x1="310\.0" y1="106\.0" x2="370\.0" y2="92\.0"/);
  const rep = u.t.match(/<line x1="303\.0" y1="([\d.]+)" x2="379\.0" y2="([\d.]+)"/);
  assert.ok(rep, 'repet saknas');
  assert.equal(rep[1], rep[2]);
  assert.match(u.s, /F_s=10\\cdot3=30/);
});

test('4.239 och 4.418 har formlerna i formelformat', () => {
  assert.match(fy1.find((x) => x.id === '4.239').s, /\\\(F_s\(x\)=30\\left\(1-\\dfrac\{x\}\{3\{,\}0\}\\right\)\\\) N\./);
  assert.match(fy1.find((x) => x.id === '4.418').s, /Kraftjämvikt: \\\(F_L=F_g\+F_s\\\)/); // facit enligt mallen 2026-12-21
});
