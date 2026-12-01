'use strict';
// AI-banken, spelträd (kap 3), kortare uppgifter (2026-12-01, tools/ai-speltrad-kortare-2026-12-01.py).
// Flervalen i kapitel 3 finns bara i Kunskapsgymmets delkort; papperet (t) har öppna frågor, utom
// påståendelistan 3.14 b, som också är omskriven på papperet (”Vilka av påståendena om alfa–beta stämmer?”).
const PAPPERSFLERVAL = new Set(['3.14b']);
const kgFlerval = (id, et) => /^3\./.test(id) && !PAPPERSFLERVAL.has(id + et);
const PAPPERSFRAGA = new Set(['3.14b']);
module.exports = { PAPPERSFLERVAL, kgFlerval, PAPPERSFRAGA };
