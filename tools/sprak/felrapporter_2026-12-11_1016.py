r"""Felrapporter från Uppgiftslabbet 2026-12-11 10:16 och sökning efter liknande inledningar.

Rapporterna:
- Ma3c 1.41 och 1.46: ”Fortfarande konstigt. Börja inte med ’Förenkla eller faktorisera’.” Bankens text ändrades redan
  2026-12-07 (a) Förenkla …, b) Faktorisera …). Uppgiftslabbet visar sparade blad med uppgiftstexten från när bladet
  sparades (sparUppgifterUrDokument tar snapshot före banken). Ett blad som sparades före 7 december visar därför
  fortfarande den gamla texten. Korten ändras inte här.
- Ma3c 1.14: läraren bedömer uppgiften som 0/3/0 (visa sekantens lutning, gränsvärde, tangentens ekvation). Nivån
  ändras till C, 0/3/0, och delarna till C, 0/1/0. Träningsnivån höjs från 2 till 3.

Liknande inledningar i alla banker (användarens önskan: delfrågan säger själv vad som ska göras, och inledningen
upprepas inte):
1. Gemensam instruktion som inte passar alla delar: Ma3c 1.1092–1.1099 (”Förenkla så långt som möjligt.” men c) är
   ”Skriv som ett enda bråk”). Inledningen tas bort, och a) och b) får ”Förenkla …”.
2. Inledning som delarna upprepar med egna frågor:
   - Ma1 0.102, 0.105, 0.108 (”Lös uppgifterna.”), 0.1290–0.1301 (”Beräkna delen.” + ”Hur mycket är …?”),
     2.32 (”Bestäm först m och svara sedan på följdfrågan.”);
   - Fy1 7.140, 7.160, 7.190, 7.191 (”Beräkna följande.” + egen fråga), 7.166, 7.167, 7.176, 7.177 (”Bestäm
     sluttemperaturen i varje försök.” + ”Vilken sluttemperatur …?”; förbehållet om värmeförluster står kvar);
   - Ma4 1.36, 1.143 (”Bestäm det saknade värdet.” + ”Bestäm cos x.”), 4.53 (värdena på z₁ och z₂ stod i a).
3. Delkort i Kunskapsgymmet där spelIntro och delens fråga säger samma sak (”Utveckla uttrycket.” + ”Utveckla
   (x+4)(x−2).”): Ma2 1.46, 1.52, 1.134, 1.196 och Ma4 1.85, 2.171, 2.194 får tomt spelIntro. Pappersversionen
   (”Utveckla. a) … b) …”) står kvar, eftersom alla delar där är samma sorts uppgift.

Inledningar med en metod eller ett villkor (”Använd trigonometriska ettan.”, ”Använd radianmått.”, ”Lös
uppgifterna med en potensekvation.”) står kvar.

  python tools/sprak/felrapporter_2026-12-11_1016.py
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from sprakverktyg import Bank, lit  # noqa: E402


def inre(s):
    return lit(s)[1:-1]


def byt(B, id_, gammal, ny, antal):
    """Byt alla förekomster av en textbit i objektet. antal = väntat antal förekomster."""
    txt = B.byte.get(id_, B.text(id_))
    g = inre(gammal)
    assert txt.count(g) == antal, (id_, gammal[:60], txt.count(g), antal)
    txt = txt.replace(g, inre(ny))
    json.loads(txt)
    B.byte[id_] = txt


def falt(B, id_, nyckel, gammal, ny):
    """Byt ett fältvärde (sträng) där fältet har exakt värdet gammal."""
    txt = B.byte.get(id_, B.text(id_))
    traffar = 0
    for k in (lit(nyckel), json.dumps(nyckel)):
        for sep in (': ', ':'):
            traffar += txt.count(k + sep + lit(gammal))
    assert traffar >= 1, (id_, nyckel, gammal[:60])
    for k in (lit(nyckel), json.dumps(nyckel)):
        for sep in (': ', ':'):
            txt = txt.replace(k + sep + lit(gammal), k + sep + lit(ny))
    json.loads(txt)
    B.byte[id_] = txt


def tom_intro(B, id_):
    q = B.obj(id_)
    falt(B, id_, 'spelIntro', q['spelIntro'], '')


# ------------------------------------------------------------------ Ma3c (mato1)
B = Bank('mato1')
txt = B.text('1.14')
assert txt.count('"niva": "E"') == 4 and txt.count('"poang": "1/0/0"') == 3, '1.14'
assert txt.count('"poang": "3/0/0"') == 1 and txt.count('"traningsniva": 2') == 1, '1.14'
txt = txt.replace('"niva": "E"', '"niva": "C"').replace('"poang": "1/0/0"', '"poang": "0/1/0"')
txt = txt.replace('"poang": "3/0/0"', '"poang": "0/3/0"').replace('"traningsniva": 2', '"traningsniva": 3')
B.byte['1.14'] = txt
q = json.loads(txt)
assert q['niva'] == 'C' and q['poang'] == '0/3/0' and q['traningsniva'] == 3
assert all(d['niva'] == 'C' and d['poang'] == '0/1/0' for d in q['spelDelar'])

for n in range(1092, 1100):
    id_ = f'1.{n}'
    q = B.obj(id_)
    intro = q['spelIntro']
    byt(B, id_, intro, '', 2)  # i t och i spelIntro
    byt(B, id_, '<p>a) \\(', '<p>a) Förenkla \\(', 1)
    byt(B, id_, '<p>b) \\(', '<p>b) Förenkla \\(', 1)
    for d in q['spelDelar'][:2]:
        f = d['fraga']
        assert f.startswith('\\('), (id_, f)
        falt(B, id_, 'fraga', f, 'Förenkla ' + f)
n = B.spara()
print('mato1', n)

# ------------------------------------------------------------------ Ma1
B = Bank('ma1')
for id_ in ('0.102', '0.105', '0.108'):
    byt(B, id_, '<p>Lös uppgifterna.</p>', '', 1)
for n in range(1290, 1302):
    id_ = f'0.{n}'
    intro = {range(1290, 1294): 'Beräkna delen.', range(1294, 1298): 'Beräkna andelen i procent.',
             range(1298, 1302): 'Beräkna det hela.'}
    text = next(v for k, v in intro.items() if n in k)
    byt(B, id_, f'<p>{text}</p>', '', 1)
byt(B, '2.32', '<p>Bestäm först \\(m\\) och svara sedan på följdfrågan.</p>', '', 4)
byt(B, '2.32', 'Bestäm därefter linjens nollställe.', 'Bestäm linjens nollställe.', 2)
for linje in ('\\(y=2x+m\\) går', '\\(y=-3x+m\\) går', '\\(y=0{,}5x+m\\) går'):
    byt(B, '2.32', linje, 'Linjen ' + linje, 2)
print('ma1', B.spara())

# ------------------------------------------------------------------ Fy1
B = Bank('fy1')
byt(B, '7.140', '<p>Beräkna följande.</p>', '', 2)
byt(B, '7.160', '<p>Beräkna tiden och verkningsgraden i följande fall.</p>', '', 4)
byt(B, '7.190', '<p>Beräkna följande storheter.</p>', '', 1)
byt(B, '7.190', '<p>Beräkna energin för följande fasändringar.</p>', '', 3)
byt(B, '7.191', '<p>Beräkna följande storheter.</p>', '', 1)
for id_, mening, antal in (('7.166', 'Bestäm sluttemperaturen i varje blandning. ', 4),
                           ('7.167', 'Bestäm sluttemperaturen i varje försök. ', 4),
                           ('7.176', 'Bestäm den specifika värmekapaciteten i varje försök. ', 5),
                           ('7.177', 'Bestäm sluttemperaturen i varje försök. ', 5)):
    byt(B, id_, mening, '', antal)
print('fy1', B.spara())

# ------------------------------------------------------------------ Ma2: delkort
B = Bank('ma2')
for id_ in ('1.46', '1.52', '1.134', '1.196'):
    tom_intro(B, id_)
print('ma2', B.spara())

# ------------------------------------------------------------------ Ma4 (mato2)
B = Bank('mato2')
for id_ in ('1.85', '2.171', '2.194'):
    tom_intro(B, id_)
byt(B, '1.36', '<p>Bestäm det saknade trigonometriska värdet exakt.</p>', '', 2)
byt(B, '1.143', '<p>Bestäm det saknade värdet. Använd kvadranten för att avgöra om värdet är positivt eller negativt.</p>', '', 2)

q = B.obj('4.53')
z = '\\(z_1=3\\left(\\cos(20^\\circ)+i\\sin(20^\\circ)\\right)\\), \\(z_2=2\\left(\\cos(40^\\circ)+i\\sin(40^\\circ)\\right)\\). '
gap = '<br><span aria-hidden="true" style="display:block;height:7px"></span>'
ny_t = ('<p>\\(z_1=3\\left(\\cos20^\\circ+i\\sin20^\\circ\\right)\\) och '
        '\\(z_2=2\\left(\\cos40^\\circ+i\\sin40^\\circ\\right)\\).</p>'
        '<p>Bestäm absolutbelopp och argument utan att först gå över till rektangulär form.</p>'
        f'<p>a) \\(z_1z_2\\){gap}b) \\(z_1/z_2\\){gap}c) \\(z_2^2\\){gap}d) \\(1/z_1\\)</p>')
assert z in q['t']
falt(B, '4.53', 't', q['t'], ny_t)
falt(B, '4.53', 'spelIntro', q['spelIntro'],
     '<p>\\[z_1=3\\left(\\cos20^\\circ+i\\sin20^\\circ\\right),\\qquad z_2=2\\left(\\cos40^\\circ+i\\sin40^\\circ\\right).\\]</p>'
     '<p>Räkna utan att gå över till rektangulär form.</p>')
for d, uttr in zip(q['spelDelar'], ('z_1z_2', 'z_1/z_2', 'z_2^2', '1/z_1')):
    falt(B, '4.53', 'fraga', d['fraga'], f'<p>Bestäm absolutbelopp och argument för \\({uttr}\\).</p>')
print('mato2', B.spara())
