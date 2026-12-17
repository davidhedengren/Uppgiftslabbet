'use strict';
// AI kapitel 1, kortare uppgifter (användarbeslut 2026-12-01, tools/ai-kap1-kortare-2026-12-01.py).
// Äldre tester som låste den långa texten frågar här i stället efter det nya formatet:
// - flervalen i kapitel 1 finns bara i Kunskapsgymmets delkort; papperet (t) har öppna frågor,
//   utom påståendelistor och 1.15 c och 1.30 c, där en öppen fråga kan ha flera rätta svar;
// - labyrinternas grannordning står i delkortens kgInstruktion och i en rad först i huvudfacit.
const PAPPERSFLERVAL = new Set(['1.08a', '1.11c', '1.18c', '1.15c', '1.30c']);
// Spelträden (kap 3) har samma regel sedan 2026-12-01 (ai-speltrad-kortare-2026-12-01.cjs).
const K3 = require('./ai-speltrad-kortare-2026-12-01.cjs');
// Prioritetsköer, heuristik, A* och viktade vägar (2.*) har samma regel sedan 2026-12-02 (ai-informerad-kortare).
const PAPPERSFLERVAL2 = new Set(['2.11a', '2.16c', '2.20c']);
const kgFlerval = (id, et) => (/^1\./.test(id) && !PAPPERSFLERVAL.has(id + et)) || K3.kgFlerval(id, et)
  || (/^2\./.test(id) && !PAPPERSFLERVAL2.has(id + et))
  || /^4\./.test(id); // maskininlärningen sedan språkgranskningen 2026-12-02 (ai-sprak-hela-banken)
const KG_ORDNING = 'Grannarna prövas i ordningen ↑ → ↓ ←.';
// Delkortsfrågor som är omskrivna bara på papperet (öppen fråga i stället för flerval)
const PAPPERSFRAGA = new Set(['1.58b', '1.60a', '1.60b', '1.97a', '1.97b', '1.98c', '1.99c', '1.104c', '1.105c',
  // Spelkorten frågar efter det som rättas eller anger startläget. Se ai-sjalvbarande-2026-12-17.test.js.
  "1.04a", "1.05a", "1.13a", "1.21a", "1.22b", "1.23a", "1.28a", "1.29a", "2.21a", "2.30b", "2.32a", "2.32b", "2.33a",
  '1.68c', '1.14b', '1.08a', '1.11c', '1.18c', '1.108c', '2.11a', '2.16c', '2.20c', '2.70b', '2.81a', '2.108c', '2.19c', '2.119d', '4.05c', '4.13c', '4.33b', '4.33c', '4.35a', '4.35b', '4.35c', '4.47c',
  '4.51b', '4.55a', '4.68c', '4.94b', '4.94c', '3.73b', '3.73c', '3.74b', '3.74c', '3.75b', '3.75c', '3.76b', '3.77b',
  '3.80b', '3.80e', '4.12c', '4.23d', '4.27d', '4.64c', '4.72c', ...K3.PAPPERSFRAGA]);
module.exports = { PAPPERSFLERVAL, kgFlerval, KG_ORDNING, PAPPERSFRAGA };
