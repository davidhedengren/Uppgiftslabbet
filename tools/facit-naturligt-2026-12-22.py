"""Kvalitetslyftet omgång 36: nya facit till 129 kort (42 med beräkningarna i löpande text, 55 i Matf1 med rubriken
"Resonemang och beräkning" över alltihop och 32 som saknade steglista). Varje steg har en rubrik som namnger regeln, beräkningen står uppställd
och svaret använder frågans ord. Dessutom: facit som skrev "Eleven" fast personen i frågan har ett namn, och några tunga stycken
(BYT). Innehållet står i facit-naturligt-2026-12-22.txt:

    # kurs id      D deluppgift      R rubrik      P text      M beräkning      S svar

    python -X utf8 tools/facit-naturligt-2026-12-22.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def komma(tex):
    return re.sub(r'(?<=\d),(?=\d)', '{,}', tex)


def text(t):
    return re.sub(r'\\\(.*?\\\)', lambda m: komma(m[0]), t)


def bygg(rader):
    """Ett facit (eller en deluppgifts facit) i facitmallens form."""
    steg, svar = [], ''
    for typ, t in rader:
        if typ == 'R':
            steg.append(f'<p class="facit-rubrik">{text(t)}</p>')
        elif typ == 'P':
            steg[-1] += f'<p>{text(t)}</p>'
        elif typ == 'M':
            steg[-1] += f'<div class="facit-matte">\\[{komma(t)}\\]</div>'
        else:
            svar = text(t)
    assert steg and svar, rader
    lista = ''.join(f'<li>{s}</li>' for s in steg)
    return (f'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">{lista}</ol>'
            f'<p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


def las():
    kort, nu = {}, None
    for rad in open(os.path.join(HAR, 'facit-naturligt-2026-12-22.txt'), encoding='utf-8').read().splitlines():
        typ, t = rad[0], rad[2:]
        if typ == '#':
            kurs, uid = t.split()
            assert (kurs, uid) not in kort, uid
            kort[kurs, uid] = {}
            nu = kort[kurs, uid].setdefault('', [])
        elif typ == 'D':
            kort[kurs, uid].pop('', None)
            nu = kort[kurs, uid].setdefault(t, [])
        else:
            nu.append((typ, t))
    return kort


# facit skriver "Eleven" fast personen i frågan har ett namn
NAMN = {'fy1': {'2.34': 'Arvid', '3.25': 'Wilma', '3.38': 'Hugo', '3.114': 'Elin', '4.21': 'Ines', '4.369': 'Amir', '4.267': 'Theo',
                '4.450': 'Hanna', '5.167': 'Wilma', '3.439': 'Ella', '3.207': 'Leon'},
        'ma1': {'1.167': 'Albin'}, 'matf1': {'3.54': 'Hugo'},
        'mato1': {'3.617': 'Liam', '2.790': 'Arvid', '2.1230': 'Adam', '2.1299': 'Hugo'}}
BYT = {
    ('fy1', '3.439'): [('Medelaccelerationen över det korta intervallet uppskattar accelerationen vid mittpunkten. Handritade tangenter kan ge ett litet värde nära noll. Två lika hastigheter vid olika tider bevisar inte ensamma att accelerationen är noll vid mittpunkten; här används de för en uppskattning.',
                        'Intervallet är kort, så medelaccelerationen är nära accelerationen mitt i intervallet, vid 4 s. Två lika hastigheter bevisar inte ensamma att accelerationen är noll, så svaret är en uppskattning.'),
                       ('Intervallet är kort, så medelaccelerationen är nära accelerationen mitt i intervallet, vid 4 s. Tangenter ritade för hand kan ge ett värde som inte är exakt noll.', 'Intervallet är kort, så medelaccelerationen är nära accelerationen mitt i intervallet, vid 4 s. Två lika hastigheter bevisar inte ensamma att accelerationen är noll, så svaret är en uppskattning.')],
    ('fy1', '7.221'): [('Ångan kondenserar och det bildade vattnet svalnar från 100 °C till T. Det kalla vattnet värms från 11 °C till T. Energierna nedan anges i kJ. Kondensationen avger 0,050 · 2260 = 113 kJ och avsvalningen ger 0,050 · 4,18 · (100 − T) kJ.</p><div class="facit-matte">\\[\\begin{gathered}Q_{\\text{kond}}=113\\\\Q_{\\text{kyl}}=0{,}209(100-T)\\\\Q_{\\text{av}}=133{,}9-0{,}209T\\\\Q_{\\text{up}}=4{,}18m_v(T-11)\\end{gathered}\\]</div>',
                        'Ångan kondenserar, och vattnet som bildas svalnar från 100 °C till sluttemperaturen \\(T\\). Det kalla vattnet värms från 11 °C till \\(T\\). Energierna räknas i kJ.</p><div class="facit-matte">\\[\\begin{gathered}Q_{\\text{kond}}=0{,}050\\cdot2260=113\\\\Q_{\\text{kyl}}=0{,}050\\cdot4{,}18\\cdot(100-T)=20{,}9-0{,}209T\\\\Q_{\\text{av}}=113+20{,}9-0{,}209T=133{,}9-0{,}209T\\\\Q_{\\text{up}}=4{,}18m_v(T-11)\\end{gathered}\\]</div>')],
    ('fy1', '9.28'): [('Visa sambandet 1/Teff = 1/Tfys + 1/Tbio och beräkna Teff i dygn.',
                       'Visa sambandet \\(\\dfrac{1}{T_{\\text{eff}}}=\\dfrac{1}{T_{\\text{fys}}}+\\dfrac{1}{T_{\\text{bio}}}\\) och beräkna den effektiva halveringstiden \\(T_{\\text{eff}}\\) i dygn.'),
                      ('Förklara varför Teff är kortare', 'Förklara varför \\(T_{\\text{eff}}\\) är kortare')],
    ('fy2', '6.57'): [('Den resande använder ett system på utfärden och ett annat på hemfärden. Jordtvillingen kan beskriva hela förloppet i ett och samma inertialsystem. Man kan därför inte tillämpa en enda ömsesidig tidsdilatation symmetriskt på hela resan.',
                       'Tvillingen på jorden är hela tiden kvar i samma inertialsystem. Den resande har ett system på utresan och ett annat på hemresan. Därför har de två tvillingarna inte samma situation.'),
                      ('Båda tvillingarna kan jämföra sina klockor på samma plats när de återförenas.', 'Klockorna jämförs på samma plats, så båda är överens om vem som är äldst.'),
                      ('Resenären får även med kontraherade avstånd totalt 12 år.', 'Resan tar totalt 12 år ombord.'),
                      ('Den resande byter referenssystem vid vändningen; situationen för hela resan är inte symmetrisk.', 'Den resande byter inertialsystem vid vändningen. Det gör inte tvillingen på jorden.')],
    ('fy2', '6.58'): [('Kärnan ger möjlighet att bevara både energi och rörelsemängd. Dess stora massa gör att rekylenergin är så liten att den ofta kan försummas. Detta utesluter inte andra parbildningsprocesser, exempelvis med två fotoner.',
                       'Kärnan tar emot en del av rörelsemängden. Den är så tung att den nästan inte får någon rörelseenergi, och därför kan rekylenergin försummas.')],
    ('ma1', '0.589'): [('Hastigheterna måste vara konstanta under respektive tid, eller vara korrekta medelhastigheter för hela tidsperioderna. Tiderna och hastigheterna måste beskriva samma förflyttning. Om start och stopp ingår i arbetstiden måste hastighetsuppgifterna ta hänsyn till det.',
                        'Varje maskin måste hålla samma hastighet hela tiden. Om maskinerna startar, stannar eller går olika fort måste \\(v\\) vara medelhastigheten under hela tiden \\(t\\).')],
    ('mato1', '3.1108'): [('Under dygnets övriga 20 timmar måste förbrukningen totalt vara omkring 60 kWh för att uppskattningen ska stämma. Avstängd värme kan sänka förbrukningen. Uppgifter om uppvärmning och övrig elanvändning även före klockan 8 behövs.',
                           'Uppskattningen stämmer bara om stugan använder cirka 60 kWh under de andra 20 timmarna. När värmen är avstängd blir förbrukningen troligen lägre. Ägaren behöver veta om värmen var på före klockan 8 och vad annat som använder el.')],
}


def ersatt(kurs, k):
    for uid in {**NAMN.get(kurs, {}), **{i: 0 for ku, i in BYT if ku == kurs}}:
        q = k.kopia(uid)
        namn = NAMN.get(kurs, {}).get(uid)
        for o in [q] + (q.get('spelDelar') or []):
            for falt in ('t', 's'):
                v = o.get(falt)
                if not isinstance(v, str):
                    continue
                if namn and falt == 's':
                    assert namn in q['t'], uid
                    v = re.sub(r'\b[Ee]levens\b', namn if namn[-1] in 'sxz' else namn + 's', v)
                    v = re.sub(r'\b[Ee]leven\b', namn, v)
                for a, b in BYT.get((kurs, uid), []):
                    v = v.replace(a, b)
                o[falt] = v
        for a, b in BYT.get((kurs, uid), []):
            assert b in q['t'] + q['s'], (uid, b[:40])
        k.byt(q)


def main():
    kort = las()
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for (ku, uid), delar in kort.items():
            if ku != kurs:
                continue
            q = k.kopia(uid)
            if '' in delar:
                assert not q.get('spelDelar'), uid
                q['s'] = bygg(delar[''])
            else:
                assert [d['etikett'].rstrip(')') for d in q['spelDelar']] == list(delar), uid
                ut = ''
                for d in q['spelDelar']:
                    e = d['etikett'].rstrip(')')
                    d['s'] = bygg(delar[e])
                    ut += f'<div class="facit-del"><span class="facit-mark">{e})</span><div class="facit-arbete">{d["s"]}</div></div>'
                q['s'] = f'<div class="facit-v2 facit-stegvis">{ut}</div>'
            k.byt(q)
        ersatt(kurs, k)
        print(kurs, end=': ')
        k.spara('--skriv' in sys.argv)
    print(len(kort), 'kort')


if __name__ == '__main__':
    main()
