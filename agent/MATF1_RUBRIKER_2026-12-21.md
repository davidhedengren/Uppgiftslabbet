# Matf1: rubriker och formler i facit

Kvalitetslyftet fas 5. Samma arbetssätt som i [Ma4](MA4_RUBRIKER_2026-12-21.md): varje steg får en rubrik som namnger regeln eller formeln, uträkningen står på egna rader och svaret sist ([FACITMALL](FACITMALL.md)).

- Texterna: `tools/matf1-rubriker-<område>-2026-12-21.txt`
- Facit skrivs av `tools/matf1-rubriker-2026-12-21.py`, figurer och ändrade uppgiftstexter av `tools/matf1-figurer-2026-12-21.py` (körs först)
- Test: `tools/matf1-rubriker-2026-12-21.test.js`. Likheterna räknas efter med `tools/fy1-rubriker-rakna-2026-12-21.py matf1`

Från början saknade 1 185 av 1 784 facit rubriker.

| Område | Kort | Klart |
| --- | --- | --- |
| Aritmetiska och geometriska talföljder (`aritm_geom_talfoljder`) | 37 | 2026-12-22 |
| Tillämpningar av talföljder (`talfoljder_tillampningar`) | 55 | 2026-12-22 |
| Inledning till talföljder (`inledning_talfoljder`) | 32 | 2026-12-22 |
| Rekursionsformler (`rekursionsformler`) | 30 | 2026-12-22 |

### Rond 1, 2026-12-22

- Kvoten i en geometrisk talföljd heter \(k\) i alla facit, som på formelbladet. Förut blandades \(k\) och \(q\). I 2.185 står \(q\) kvar, eftersom svarsrutan heter så.
- Allmänna stycken som stod likadant på många kort är borta. De gällde ofta något annat än uppgiften.
- 2.181, 2.183 och 2.185 var nästan samma uppgift som andra kort och har nya tal.
- Fyra kort handlade om läktare. 2.186 handlar nu om sparande och 2.441 om simträning.
- 2.442 frågade om ”en storhet”. Nu är det elbilar. I 2.617 ökade en månadslön med 5 % varje månad till 90 555 kr. Nu är det försäljningen i en webbutik.
- 2.03 hade en svarsinstruktion som hörde till en annan uppgift.

### Rond 2, 2026-12-22

- 2.421, 2.430 och 2.438 var samma räkning som andra kort. Nu tränar de en summa som inte börjar på 1, en geometrisk summa och att bestämma en plats i en talföljd.
- Ledtråden till 2.697 b visade decimaltalet 1,2 i stället för värdena 1, 2, …
- 2.699 hade avrundningen i uppgiftstexten. Den står nu i instruktionen, tillsammans med att svaret ska vara i procent.
- Rekursioner räknas nu ut steg för steg med insatta tal. Förut stod ofta bara värdena.

## Kvar att göra

- 1 031 facit utan rubriker.
