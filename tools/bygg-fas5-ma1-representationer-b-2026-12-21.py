r"""Kvalitetslyft fas 5, Ma1a kapitel 2, området `representationer`, andra delen: 2.660–2.752 (79 uppgifter,
2026-12-21).

Serien har redan steglistor. Ändringarna gäller mallrubriker och ledtrådar som var lika i många uppgifter.

- Mallrubriker är utbytta mot rubriker för just uppgiften: ”Kontrollera talparen” (23 uppgifter), ”Läs av två punkter
  på grafen”, ”Läs av värdetabellen”, ”Läs av koordinaterna”, ”Läs av talparet”, ”a) Skriv formeln”, ”b) Beräkna
  värdena”, ”c) Rita grafen”, ”a) Bestäm två punkter på varje linje”, ”b) Läs av skärningspunkten”, ”Tolka sambandet”,
  ”Lös ekvationen”, ”Läs av grafen” och ”Kontrollera hela värdetabellen”.
- Ledtrådar som var lika i flera uppgifter är utbytta mot ledtrådar för just uppgiften, även i delkorten.
- 2.719: skärningspunkten stod som \((-0,1)\) och \(x=-0\). Den är \((0,\ 1)\).
- 2.670 och 2.688: ”hennes” och ”han” är ersatta.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-representationer-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import p  # noqa: E402
from fas5_hjalp import ers, rub, lt_delar, sla_ihop, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'representationer'
KT = 'Kontrollera talparen'
TVA = 'Läs av två punkter på grafen'
VT = 'Läs av värdetabellen'
KO = 'Läs av koordinaterna'
TP = 'Läs av talparet'

# id: (rubrikbyten, ledtråd)
ENKLA = {
    '2.660': ([(KT, r'Alla kolumner stämmer med \(y=240+35x\)')],
              r'Den första luckan: sätt in \(x=2\). Den andra: vilket x ger kostnaden 380 kr?'),
    '2.664': ([(KT, r'Alla kolumner stämmer med \(y=1200-75x\)')],
              r'Börja med \(x=0\). Vid 600 Wh och 0 Wh är y känt. Hur många timmar tar det?'),
    '2.666': ([(KT, r'Alla kolumner stämmer med \(y=2x-1\)')],
              r'Sätt in \(x=0\), \(x=2\) och \(x=4\) i \(2x-1\). Multiplicera först.'),
    '2.672': ([(KT, r'Alla kolumner stämmer med \(y=3x+2\)')],
              r'Sätt in \(x=1\) och \(x=3\) i \(3x+2\). Ökar y lika mycket varje steg?'),
    '2.675': ([(KT, r'Alla kolumner stämmer med \(y=80+45x\)')],
              'Vad kostar tre timmar? Hur många timmar kan man hyra för 350 kr?'),
    '2.681': ([(KT, r'Alla kolumner stämmer med \(y=200-15x\)')],
              'Hur många liter rinner ut per minut? Räkna ut mängden efter 1 och 4 minuter.'),
    '2.683': ([(KT, r'Alla kolumner stämmer med \(y=5-x\)')],
              r'Sätt in \(x=0\), \(x=1\) och \(x=5\) i \(5-x\).'),
    '2.686': ([(KT, r'Alla kolumner stämmer med \(y=4x-1\)')],
              r'Sätt in \(x=2\). Du kan också se hur mycket y ökar per steg.'),
    '2.689': ([(KT, r'Alla kolumner stämmer med \(y=40+70x\)')],
              'Var är bilen vid start? Hur många timmar tar det att komma 320 km hemifrån?'),
    '2.694': ([(KT, r'Alla kolumner stämmer med \(y=7x+5\)')],
              r'Vilket x ger \(y=19\)? Sätt sedan in \(x=7\).'),
    '2.696': ([(KT, r'Alla kolumner stämmer med \(y=60-3x\)')],
              'y minskar med 3 för varje steg i x. Vilket x ger 45? Vad blir y för 15 och 20?'),
    '2.710': ([(KT, r'Alla kolumner stämmer med \(y=10+5x\)')],
              r'Sätt in \(x=2\) och \(x=3\). Hur mycket dyrare blir det per timme?'),
    '2.712': ([(KT, r'Alla kolumner stämmer med \(y=48x\)')],
              'Hur många passagerare åker på två fulla turer? På tre?'),
    '2.715': ([(KT, r'Alla kolumner stämmer med \(y=20+35x\)')],
              r'Sätt in \(x=4\). Vilket x ger \(y=300\)?'),
    '2.728': ([(KT, r'Alla kolumner stämmer med \(y=x-6\)')],
              r'Vad blir \(4-6\)? Vilket x ger \(y=0\)?'),
    '2.738': ([(KT, r'Alla kolumner stämmer med \(y=12-1{,}5x\)')],
              'Hur många kannor har fyllts när 9 liter är kvar? Hur mycket finns kvar efter 4 kannor?'),
    '2.667': ([(KT, 'Alla fyra punkterna ligger på grafen')],
              r'Gå vågrätt från \(y=8\) till grafen. Gör likadant för de andra luckorna.'),
    '2.695': ([(KT, 'Alla tre punkterna ligger på grafen')],
              r'Gå lodrätt från \(x=2\) till grafen. Var har grafen höjden 10?'),
    '2.698': ([(KT, 'Alla fem punkterna ligger på grafen')],
              'Läs varje kolumn för sig. Var skär grafen x-axeln?'),
    '2.716': ([(KT, 'Alla fem talparen ligger på grafen')],
              'Var skär grafen y-axeln? Och var skär den x-axeln?'),
    '2.725': ([(KT, 'Alla fyra talparen ligger på linjen')],
              r'Gå lodrätt från \(x=-1\), \(x=2\) och \(x=4\) till grafen.'),
    '2.732': ([(KT, 'Varje kolumn är en punkt på linjen')],
              r'Var skär grafen y-axeln? Var har grafen höjden \(-5\) och 3?'),
    '2.740': ([(KT, 'Punkterna i tabellen ligger alla på linjen')],
              r'Var har grafen höjden 3 och \(-4\)? Var skär den y-axeln?'),
    '2.662': ([(TVA, r'Grafen går genom \((0,\ 3)\) och \((1,\ 5)\)')],
              'Var skär grafen y-axeln? Hur mycket stiger den när x ökar med 1?'),
    '2.679': ([(TVA, r'Grafen går genom \((0,\ 7)\) och \((4,\ 5)\)')],
              'Var skär grafen y-axeln? Stiger eller sjunker linjen?'),
    '2.693': ([(TVA, r'Grafen går genom \((0,\ 4)\) och \((3,\ 4)\)')],
              'Vilket y-värde har alla punkter på en vågrät linje?'),
    '2.703': ([(TVA, r'Grafen går genom \((0,\ 2)\) och \((2,\ 8)\)')],
              r'Läs av två punkter, till exempel där \(x=0\) och \(x=2\). Vilken formel ger båda?'),
    '2.718': ([(TVA, r'Grafen går genom \((0,\ -3)\) och \((2,\ 1)\)')],
              'Linjen skär y-axeln under origo. Hur mycket stiger den per steg i x?'),
    '2.726': ([(TVA, r'Grafen går genom \((0,\ 3)\) och \((3,\ 0)\)')],
              'Var skär grafen de båda axlarna? Pröva de punkterna i formlerna.'),
    '2.739': ([(TVA, r'Grafen går genom \((0,\ -2)\) och \((-3,\ 1)\)')],
              'Pröva punkten där grafen skär y-axeln och en punkt till i formlerna.'),
    '2.669': ([(VT, r'Använd kolumnerna \((0,\ 90)\) och \((6,\ 54)\)')],
              r'Vilken formel ger 90 när \(x=0\)? Pröva sedan \(x=6\).'),
    '2.674': ([(VT, r'Använd kolumnerna \((0,\ 6)\) och \((2,\ 14)\)')],
              r'Vilken formel ger 6 när \(x=0\)? Kontrollera med \(x=2\).'),
    '2.682': ([(VT, r'Använd kolumnerna \((0,\ 1)\) och \((2,\ 5)\)')],
              r'Hur mycket ökar y när x ökar med 1? Vad är y när \(x=0\)?'),
    '2.685': ([(VT, r'Använd kolumnerna \((0,\ 2)\) och \((2,\ 6)\)')],
              r'Vilken formel ger 2 när \(x=0\) och 6 när \(x=2\)?'),
    '2.709': ([(VT, r'Använd kolumnerna \((1,\ 140)\) och \((6,\ 40)\)')],
              r'Pröva \(x=1\) och \(x=6\) i varje formel.'),
    '2.717': ([(VT, r'Använd kolumnerna \((1,\ 4)\) och \((5,\ 16)\)')],
              r'Börja med \(x=1\). Kontrollera även \(x=5\).'),
    '2.731': ([(VT, r'Använd kolumnerna \((-4,\ 0)\) och \((6,\ 5)\)')],
              r'Vilken formel ger 2 när \(x=0\)? Pröva sedan \(x=6\).'),
    '2.671': ([(KO, r'Linjerna möts där \(x=4\) och \(y=8\)')],
              'Var korsar linjerna varandra? Läs av tiden och djupet där.'),
    '2.704': ([(KO, r'Linjerna möts där \(x=2\) och \(y=5\)')],
              'Var möts linjerna? Kontrollera punkten i båda formlerna.'),
    '2.707': ([(KO, r'Linjerna möts där \(x=3\) och \(y=4\)')],
              'Följ båda linjerna till punkten där de korsar varandra.'),
    '2.736': ([(KO, r'Linjerna möts där \(x=-2\) och \(y=-3\)')],
              'Skärningspunkten ligger till vänster om y-axeln och under x-axeln.'),
    '2.697': ([(TP, r'Gå vågrätt från \(y=8\) till grafen')],
              'Gå vågrätt från 8 på y-axeln till grafen.'),
    '2.701': ([(TP, r'Grafen skär x-axeln där \(y=0\)')],
              r'Där grafen skär x-axeln är \(y=0\).'),
    '2.706': ([(TP, r'Grafen skär y-axeln där \(x=0\)')],
              r'Där grafen skär y-axeln är \(x=0\).'),
    '2.724': ([(TP, r'Gå lodrätt från \(x=-2\) till grafen')],
              r'Gå lodrätt från \(-2\) på x-axeln till grafen.'),
    '2.668': ([('a) Skriv formeln', r'a) ”Det dubbla värdet av \(x\)” är \(2x\)'),
               ('b) Beräkna värdena', r'b) Sätt in \(x=0\), 1, 3 och 4'),
               ('c) Rita grafen', 'c) Pricka in punkterna och dra linjen')],
              r'”Det dubbla värdet av x” är \(2x\). Börja på 8 och dra ifrån det.'),
    '2.714': ([('a) Skriv formeln', r'a) ”10 minus \(x\)” blir \(10-x\)'),
               ('b) Beräkna värdena', r'b) Sätt in \(x=0\), 2, 4 och 6'),
               ('c) Rita grafen', r'c) Rita linjen för \(0\le x\le10\)')],
              'Skriv ”10 minus x” med räknetecken. Vilka y-värden får du för x = 0, 2, 4 och 6?'),
    '2.727': ([('a) Skriv formeln', r'a) ”Två mer än \(x\)” blir \(x+2\)'),
               ('b) Beräkna värdena', r'b) Sätt in \(x=-2\), 0, 1 och 3'),
               ('c) Rita grafen', 'c) Dra en rät linje genom punkterna')],
              '”Två mer än x” betyder att du lägger till 2. Varje kolumn i tabellen blir en punkt.'),
    '2.734': ([('a) Skriv formeln', r'a) Dela \(x\) med två och dra bort ett'),
               ('b) Beräkna värdena', r'b) Sätt in \(x=-4\), 0, 2 och 6'),
               ('c) Rita grafen', 'c) Linjen genom punkterna i tabellen')],
              r'Skriv först \(\frac x2\). Dra sedan bort 1.'),
    '2.699': ([('a) Bestäm två punkter på varje linje', r'a) Två punkter på \(y=2x+1\) och två på \(y=-x+4\)'),
               ('b) Läs av skärningspunkten', r'b) Linjerna möts i \((1,\ 3)\)')],
              r'Räkna ut två punkter på varje linje, till exempel med \(x=0\) och \(x=-1\).'),
    '2.700': ([('a) Bestäm två punkter på varje linje', r'a) Två punkter på \(y=3-2x\) och två på \(y=x+6\)'),
               ('b) Läs av skärningspunkten', r'b) Linjerna möts i \((-1,\ 5)\)')],
              r'\(3-2x\) är samma sak som \(-2x+3\). Räkna ut två punkter på varje linje.'),
    '2.719': ([('a) Bestäm två punkter på varje linje', r'a) Två punkter på \(y=x+1\) och två på \(y=2x+1\)'),
               ('b) Läs av skärningspunkten', r'b) Linjerna möts i \((0,\ 1)\)'),
               (r'\(x=-0\)', r'\(x=0\)'), (r'\((-0,1)\)', r'\((0,\ 1)\)')],
              'Båda linjerna har samma konstantterm. Vad betyder det för skärningen?'),
    '2.735': ([('a) Bestäm två punkter på varje linje', r'a) Två punkter på \(y=x-3\) och två på \(y=-x+5\)'),
               ('b) Läs av skärningspunkten', r'b) Linjerna möts i \((4,\ 1)\)')],
              r'Räkna ut y för \(x=0\) och \(x=4\) på båda linjerna.'),
    '2.747': ([('a) Bestäm två punkter på varje linje', r'a) Två punkter på \(y=0{,}5x+2\) och två på \(y=-x-1\)'),
               ('b) Läs av skärningspunkten', r'b) Linjerna möts i \((-2,\ 1)\)')],
              r'Välj jämna x-värden till \(0{,}5x+2\), så att y blir ett heltal.'),
    '2.691': ([('Tolka sambandet', 'Grundavgift 40 kr och 12 kr per kilometer')], None),
    '2.692': ([('Tolka sambandet', 'Ljuset börjar på 20 cm och blir 1,5 cm kortare per timme')], None),
    '2.750': ([('Läs av grafen', r'Läs av grafen för \(x=1\), 2, 3 och 4')], None),
    '2.702': ([('Kontrollera hela värdetabellen', 'De andra kolumnerna stämmer med grafen')],
              'Läs av grafen för varje x i tabellen och jämför.'),
    '2.711': ([('Kontrollera hela värdetabellen', r'De andra kolumnerna stämmer med \(y=80-2x\)')],
              r'Sätt in varje x i \(80-2x\) och jämför med tabellen.'),
    '2.721': ([('c) Rita grafen', 'c) Tiden på den vågräta axeln, avståndet på den lodräta')], None),
    '2.720': ([], 'Vad är x på y-axeln, och vad är y på x-axeln?'),
    '2.749': ([], r'Sätt först \(x=0\) och sedan \(y=0\) i \(2x-5\).'),
}

# id: (rubrikbyten i del b, ledtråd a, ledtråd b)
DELAR = {
    '2.677': ([('Lös ekvationen', r'Lös \(12-2x=2\)')], r'Ersätt x med 3 i \(12-2x\).',
              r'Vilket x gör att \(12-2x\) blir 2?'),
    '2.713': ([('Lös ekvationen', r'Lös \(3x+1=31\)')], r'Ersätt x med 5 i \(3x+1\).',
              r'Vilket x gör att \(3x+1\) blir 31?'),
    '2.722': ([('Lös ekvationen', r'Lös \(2x+5=13\)')], r'Vad blir \(2\cdot0\)?', 'Dra först bort 5 från 13.'),
    '2.730': ([('Lös ekvationen', r'Lös \(4-3x=-8\)')], r'Sätt in \(x=-2\) med parentes. Vad är \(-3\cdot(-2)\)?',
              r'Vilket x gör att \(4-3x\) blir \(-8\)?'),
    '2.690': ([], r'På y-axeln är \(x=0\). Vad blir \(4\cdot0-8\)?', r'På x-axeln är \(y=0\). När är \(4x-8=0\)?'),
    '2.741': ([], r'Sätt in \(x=0\) i \(-2x-6\).', r'Vilket x gör att \(-2x-6\) blir 0?'),
}

TEXT = {
    '2.670': ('Ett av hennes \\(y\\)-värden är fel.', 'Ett av \\(y\\)-värdena är fel.'),
    '2.688': ('I en kolumn har han lagt ihop', 'I en kolumn har Ali lagt ihop'),
}


def enkel_andring(uid):
    byten, lt = ENKLA[uid]

    def f(g):
        assert not g.get('spelDelar'), uid
        d = ers(g, _=[rub(o, n) if not o.startswith('\\(') else (o, n) for o, n in byten]) if byten else {}
        if lt is not None:
            d['ledtrad'] = p(lt)
        return d
    return f


def del_andring(uid):
    byten, lta, ltb = DELAR[uid]

    def f(g):
        d = lt_delar(g, a=lta, b=ltb)
        if byten:
            d = sla_ihop(ers(g, b=[rub(o, n) for o, n in byten]), d)
        return d
    return f


def text_andring(uid):
    gammal, ny = TEXT[uid]

    def f(g):
        assert g['t'].count(gammal) == 1, uid
        return dict(t=g['t'].replace(gammal, ny))
    return f


ANDRINGAR = {}
for _uid in ENKLA:
    ANDRINGAR[_uid] = enkel_andring(_uid)
for _uid in DELAR:
    ANDRINGAR[_uid] = del_andring(_uid)
for _uid in TEXT:
    assert _uid not in ANDRINGAR
    ANDRINGAR[_uid] = text_andring(_uid)

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
