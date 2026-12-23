/* Räknar om svar som visas i kPa, kN, mSv … till grundenheten, så att äldre test kan jämföra med sina
   oberoende fysikmodeller i SI-enheter. Faktorn läses från enheten på kortet: stämmer inte tal och enhet
   överens faller testet. Listan är rutorna i tools/svarsruta-med-facits-enhet-2026-12-23.py. */
'use strict';
const PREFIX = { k: 1e3, c: 1e-2, m: 1e-3, 'µ': 1e-6 };
const RUTOR = {
  fy1: { '9.341': { 2: 'Bq' }, '9.351': 'm', '9.377': 'Sv', '9.378': { 1: 'Sv' }, '9.379': 'Sv', '9.386': { 1: 'Sv' }, '9.387': 'Sv',
    '6.436': { 0: 'Pa', 1: 'Pa' }, '6.437': { 0: 'Pa' }, '6.442': { 0: 'Pa', 2: 'Pa' }, '6.444': { 0: 'Pa', 1: 'Pa', 2: 'Pa' }, '6.445': { 0: 'Pa' },
    '6.452': 'N', '6.454': { 0: 'Pa' }, '6.457': { 0: 'Pa' }, '6.458': { 0: 'Pa', 1: 'Pa' }, '6.464': { 0: 'Pa', 1: 'Pa' }, '6.470': { 0: 'N' },
    '6.476': { 0: 'N', 1: 'N' }, '4.1155': 'N', '4.1369': 'N', '2.384': 'm', '8.930': 'Ω', '5.863': 'J' },
  fy2: { '3.348': 'm', '1.102': { 0: 'N', 1: 'N', 2: 'N' }, '1.106': { 0: 'N' }, '1.108': { 1: 'N', 2: 'N' }, '1.110': { 2: 'N' }, '5.338': { 2: 'm' },
    '2.426': 'm', '2.375': 'm', '2.382': 'Hz', '3.384': 'm', '3.397': { 2: 'm' }, '4.451': 'W', '4.458': 'W', '4.463': 'W', '4.464': 'W',
    '4.472': { 0: 'W' }, '1.139': 'N', '1.141': 'N' },
};
const ganger = (v, f) => (typeof v === 'number' ? Number((v * f).toPrecision(15)) : v);
function faktor(id, enhet, grund) {
  if (enhet === grund) return 1;
  if (enhet.slice(1) !== grund || !PREFIX[enhet[0]]) throw new Error(`${id}: ${enhet} är inte ${grund} med prefix`);
  return PREFIX[enhet[0]];
}

/* Ändrar den inlästa banken (inte filen) och returnerar den. */
module.exports = function iGrundenhet(bank, kurs) {
  for (const [id, rutor] of Object.entries(RUTOR[kurs])) {
    const q = bank.find((x) => x.id === id);
    if (typeof rutor === 'string') {
      const f = faktor(id, q.svarEnhet, rutor);
      q.rättSvar = ganger(q.rättSvar, f); q.tolerans = ganger(q.tolerans, f); q.svarEnhet = rutor;
      continue;
    }
    for (const [i, grund] of Object.entries(rutor)) {
      const f = faktor(id, q.svarEnhet[i], grund), del = q.spelDelar && q.spelDelar[i];
      q.rättSvar[i] = ganger(q.rättSvar[i], f); q.tolerans[i] = ganger(q.tolerans[i], f); q.svarEnhet[i] = grund;
      if (!del) continue;
      if (del.rättSvar != null) del.rättSvar = ganger(del.rättSvar, f);
      if (del.tolerans != null) del.tolerans = ganger(del.tolerans, f);
      if (del.svarEnhet) del.svarEnhet = grund;
    }
  }
  return bank;
};
