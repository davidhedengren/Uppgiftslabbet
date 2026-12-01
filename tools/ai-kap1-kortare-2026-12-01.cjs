'use strict';
// AI kapitel 1, kortare uppgifter (användarbeslut 2026-12-01, tools/ai-kap1-kortare-2026-12-01.py).
// Äldre tester som låste den långa texten frågar här i stället efter det nya formatet:
// - flervalen i kapitel 1 finns bara i Kunskapsgymmets delkort; papperet (t) har öppna frågor,
//   utom påståendelistor och 1.15 c och 1.30 c, där en öppen fråga kan ha flera rätta svar;
// - labyrinternas grannordning står i delkortens kgInstruktion och i en rad först i huvudfacit.
const PAPPERSFLERVAL = new Set(['1.08a', '1.11c', '1.18c', '1.15c', '1.30c']);
const kgFlerval = (id, et) => /^1\./.test(id) && !PAPPERSFLERVAL.has(id + et);
const KG_ORDNING = 'Grannarna prövas i ordningen ↑ → ↓ ←.';
// Delkortsfrågor som är omskrivna bara på papperet (öppen fråga i stället för flerval)
const PAPPERSFRAGA = new Set(['1.58b', '1.60a', '1.60b', '1.97a', '1.97b', '1.98c', '1.99c', '1.104c', '1.105c',
  '1.68c', '1.14b', '1.08a', '1.11c', '1.18c', '1.108c']);
module.exports = { PAPPERSFLERVAL, kgFlerval, KG_ORDNING, PAPPERSFRAGA };
