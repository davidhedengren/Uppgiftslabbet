"""Fy1: figur och enklare text i 4.316/4.317 samt inget summatecken i facit.

Användarbeslut 2026-12-21: uppgiften om lasten i två snören (4.317) var svår att
tolka. Den får en figur i stället för texten om att snörena ”går symmetriskt åt
var sin sida i ett vertikalt plan”. Samma typ av formulering tas bort i 4.97,
4.236, 4.316 och 4.500. Summatecknet (\\sum) används inte längre i Fy1-facit:
jämvikt skrivs F_upp = F_ned, momentjämvikt M_moturs = M_medurs och
kraftresultanten F_res.

Skriptet ändrar bankfilen direkt (textersättningar på den råa filen, så att
formateringen bevaras) och är inte tänkt att köras två gånger.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
from fy1_snoren_figurer_2026_12_21 import FIG_4316, FIG_4317, FIG_4317_FACIT  # noqa: E402

BANK = os.path.join(os.path.dirname(__file__), '..', 'uppgifter.js')


def esc(s):
    return json.dumps(s, ensure_ascii=False)[1:-1]


def ersatt(raw, old, new, antal=None):
    o, n = esc(old), esc(new)
    k = raw.count(o)
    if k == 0 or (antal is not None and k != antal):
        raise SystemExit(f'Fel antal ({k}, väntat {antal}) för: {old[:90]}')
    return raw.replace(o, n), k


def objekt_span(raw, uid):
    a = raw.index(f'\n  {{\n    "id": "{uid}",')
    b = raw.index('\n  }', a + 5)
    return a, b


def ersatt_i_objekt(raw, uid, old, new):
    a, b = objekt_span(raw, uid)
    del_ = raw[a:b]
    o, n = esc(old), esc(new)
    if del_.count(o) != 1:
        raise SystemExit(f'{uid}: {del_.count(o)} träffar för {old[:80]}')
    return raw[:a] + del_.replace(o, n) + raw[b:]


def satt_falt(raw, uid, falt, gammalt, nytt):
    a, b = objekt_span(raw, uid)
    del_ = raw[a:b]
    o = f'"{falt}": {gammalt}'
    if del_.count(o) != 1:
        raise SystemExit(f'{uid}: fältet {o} hittades {del_.count(o)} gånger')
    return raw[:a] + del_.replace(o, f'"{falt}": {nytt}') + raw[b:]


def lista(*steg):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
            + ''.join(f'<li>{s}</li>' for s in steg[:-1]) + '</ol>' + steg[-1] + '</div>')


# ---------------------------------------------------------------- 4.317
T_4317_GAMMAL = ('<p>En last med massan 72 kg ska hänga stilla i två likadana lätta snören. Snörena går '
                 'symmetriskt åt var sin sida i ett vertikalt plan. Varje snöre får belastas med högst 500 N.</p>'
                 '<p>Vilken är den minsta vinkeln mellan snörena och horisontalplanet?</p>')
T_4317 = ('<p>En ljuskrona med massan 72 kg ska hänga i två likadana linor från taket. Linorna ska bilda '
          'lika stora vinklar α med taket. Varje lina tål högst 500 N.</p>' + FIG_4317
          + '<p>Hur liten får vinkeln α vara?</p>')
S_4317 = lista(
    '<p class="facit-rubrik">Givet och sökt</p>'
    '<div class="facit-matte">\\[\\begin{aligned}&m=72\\ \\mathrm{kg}\\\\&S\\le500\\ \\mathrm N\\end{aligned}\\]</div>'
    '<p>\\(S\\) är kraften i en lina. Sökt: den minsta vinkeln \\(\\alpha\\) mellan linorna och taket.</p>',
    '<p class="facit-rubrik">Tyngdkraften: \\(F_g=mg\\)</p>'
    '<div class="facit-matte">\\[F_g=72\\cdot9{,}82=707{,}04\\ \\mathrm N\\]</div>',
    '<p class="facit-rubrik">Rita krafterna på ljuskronan</p>' + FIG_4317_FACIT
    + '<p>Varje lina drar snett uppåt. Bara den lodräta delen \\(S\\sin\\alpha\\) hjälper till att bära '
      'ljuskronan. De vågräta delarna är lika stora och tar ut varandra.</p>',
    '<p class="facit-rubrik">Lodrät jämvikt: \\(F_{\\text{upp}}=F_{\\text{ned}}\\)</p>'
    '<div class="facit-matte">\\[2S\\sin\\alpha=F_g\\]</div>',
    '<p class="facit-rubrik">Mindre vinkel kräver större linkraft, så sätt \\(S=500\\ \\mathrm N\\)</p>'
    '<p>När \\(\\alpha\\) minskar blir \\(\\sin\\alpha\\) mindre. Då måste \\(S\\) bli större för att bära '
    'samma tyngd. Den minsta vinkeln får vi när linorna drar med den största tillåtna kraften.</p>'
    '<div class="facit-matte">\\[\\sin\\alpha=\\frac{F_g}{2S}=\\frac{707{,}04}{2\\cdot500}=0{,}70704\\]</div>'
    '<div class="facit-matte">\\[\\alpha=\\arcsin0{,}70704\\approx45^\\circ\\]</div>',
    '<p class="facit-svar"><strong>Svar:</strong> Vinkeln måste vara minst 45°.</p>')
L_4317_GAMMAL = '<p>Hur ska vinkeln ändras för att en större andel av snörkraften ska bära lasten?</p>'
L_4317 = ('<p>Bara den lodräta delen av kraften i en lina bär ljuskronan. Blir kraften i linan större '
          'eller mindre när vinkeln α minskar?</p>')

# ---------------------------------------------------------------- 4.316
T_4316_GAMMAL = ('<p>En last med massan 45 kg hänger stilla i två lätta snören i samma vertikala plan. '
                 'Snörena går åt motsatta sidor och bildar båda vinkeln 40° mot horisontellt.</p>'
                 '<p>Bestäm kraften i ett snöre.</p>')
T_4316 = ('<p>En boxningssäck med massan 45 kg hänger stilla i två kedjor från taket. Båda kedjorna '
          'bildar vinkeln 40° med taket.</p>' + FIG_4316 + '<p>Hur stor är kraften i en av kedjorna?</p>')
S_4316 = lista(
    '<p class="facit-rubrik">Givet och sökt</p>'
    '<div class="facit-matte">\\[\\begin{aligned}&m=45\\ \\mathrm{kg}\\\\&\\alpha=40^\\circ\\end{aligned}\\]</div>'
    '<p>Sökt: kraften \\(S\\) i en kedja. Kedjorna lutar lika mycket åt var sitt håll, så krafterna i dem '
    'är lika stora.</p>',
    '<p class="facit-rubrik">Tyngdkraften: \\(F_g=mg\\)</p>'
    '<div class="facit-matte">\\[F_g=45\\cdot9{,}82=441{,}9\\ \\mathrm N\\]</div>',
    '<p class="facit-rubrik">Lodrät jämvikt: \\(F_{\\text{upp}}=F_{\\text{ned}}\\)</p>'
    '<p>Varje kedja drar uppåt med den lodräta delen \\(S\\sin40^\\circ\\). De vågräta delarna tar ut varandra.</p>'
    '<div class="facit-matte">\\[2S\\sin40^\\circ=441{,}9\\]</div>',
    '<p class="facit-rubrik">Lös ut \\(S\\)</p>'
    '<div class="facit-matte">\\[S=\\frac{441{,}9}{2\\sin40^\\circ}\\approx344\\ \\mathrm N\\]</div>',
    '<p class="facit-svar"><strong>Svar:</strong> Ungefär 344 N.</p>')
L_4316_GAMMAL = '<p>Hur stor del av varje snörkraft bär lasten?</p>'
L_4316 = '<p>Hur stor del av kraften i en kedja drar rakt uppåt?</p>'

# ------------------------------------------------- liknande texter med figur
LIKNANDE = [
    ('<p>Ett trafikljus med massan 120 kg hänger stilla i två lätta linor i samma vertikala plan. Linorna går '
     'åt motsatta sidor och bildar 35° respektive 43° med ett horisontellt tak.</p>',
     '<p>Ett trafikljus med massan 120 kg hänger stilla i två linor från taket. Linorna bildar 35° respektive '
     '43° med taket.</p>', 4),
    ('<p>En klättrare med massan 78 kg hänger stilla i två rep. Det första bildar 25° och det andra 40° med '
     'lodlinjen, åt motsatta sidor i samma vertikala plan.</p>',
     '<p>En klättrare med massan 78 kg hänger stilla i två rep. Det ena repet bildar 25° och det andra 40° '
     'med lodlinjen.</p>', 4),
    ('<p>En lampa med massan 4,0 kg hänger stilla i två snören från taket.',
     '<p>En lampa med massan 4,0 kg hänger stilla i två lätta snören från taket.', 1),
    ('<p>Snörena går åt motsatta sidor i samma vertikala plan. Bortse från deras massa.</p>', '', 1),
]

# ------------------------------------------------------------ summatecknet
M_MO, M_ME = '\\(M_{\\text{moturs}}=M_{\\text{medurs}}\\)', '\\(M_{\\text{medurs}}=M_{\\text{moturs}}\\)'
UPP, HV = '\\(F_{\\text{upp}}=F_{\\text{ned}}\\)', '\\(F_{\\text{höger}}=F_{\\text{vänster}}\\)'
RES0 = '\\(F_{\\text{res}}=0\\)'
PLAN = 'så krafterna längs planet tar ut varandra'
SUMMOR = [
    # särfall
    ('Konstant fart: \\(\\sum F_x=0\\) och \\(\\sum F_y=0\\)',
     'Konstant fart: krafterna tar ut varandra både vågrätt och lodrätt'),
    ('Jämvikt: \\(\\sum F_x=0\\) och \\(\\sum F_y=0\\) för snörkraftens komposanter',
     'Jämvikt: snörkraftens komposanter tar ut de andra krafterna vågrätt och lodrätt'),
    ('Jämvikt: \\(\\sum F_x=0\\) och \\(\\sum F_y=0\\) med vinklarna mot taket',
     'Jämvikt vågrätt och lodrätt, med vinklarna mot taket'),
    ('Jämvikt: \\(\\sum F_x=0\\) och \\(\\sum F_y=0\\)',
     'Jämvikt: krafterna tar ut varandra både vågrätt och lodrätt'),
    ('Normalkraften är vinkelrät mot ytan: \\(\\sum F_x=0\\Rightarrow N=F\\)',
     'Normalkraften är vinkelrät mot ytan: vågrät jämvikt ger \\(N=F\\)'),
    ('Kraftsumma: \\(\\sum F_y=120-120\\)', 'Kraftsumma: \\(F_{\\text{res}}=120-120\\)'),
    ('\\[\\sum F_y=0\\]', '\\[F_{\\text{res}}=0\\]'),
    ('Jämvikt kräver \\(\\sum F=0\\) och \\(\\sum M=0\\)',
     'Jämvikt kräver \\(F_{\\text{res}}=0\\) och att momenten tar ut varandra'),
    ('Byt plats: \\(\\sum M\\) ändras om armarna är olika', 'Byt plats: momenten ändras om armarna är olika'),
    ('Använd kraftjämvikt \\(\\sum F=0\\)', 'Använd kraftjämvikt: \\(F_{\\text{res}}=0\\)'),
    # konstant fart längs ett lutande plan
    ('Konstant fart: \\(\\sum F_x=0\\) i båda fallen', f'Konstant fart: krafterna längs planet tar ut varandra i båda fallen'),
    ('Konstant fart: \\(\\sum F_x=0\\) uppför: ', f'Konstant fart uppför, {PLAN}: '),
    ('Konstant fart: \\(\\sum F_x=0\\) utan friktion: ', f'Konstant fart utan friktion, {PLAN}: '),
    ('Konstant fart: \\(\\sum F_x=0\\): ', f'Konstant fart, {PLAN}: '),
    # moment
    ('\\(\\sum M_{\\text{moturs}}=\\sum M_{\\text{medurs}}\\)', M_MO),
    ('\\(\\sum M_{\\text{medurs}}=\\sum M_{\\text{moturs}}\\)', M_ME),
    ('\\(\\sum M_\\text{medurs}=\\sum M_\\text{moturs}\\)', M_ME),
    ('\\(\\sum M=0\\) kring kanten kring bordskanten', M_MO + ' kring bordskanten'),
    ('\\(\\sum M=0\\) kring kanten kring högra stödet', M_MO + ' kring högra stödet'),
    (', \\(\\sum M=0\\) kring kanten: \\(\\tan', ': \\(\\tan'),
    ('\\(\\sum M=0\\) kring kanten', M_MO + ' kring kanten'),
    # krafter
    ('\\(\\sum F_y=0\\)', UPP),
    ('Vågrät jämvikt: \\(\\sum F_x=0\\)', 'Vågrät jämvikt: ' + HV),
    ('\\(\\sum F=0\\Rightarrow', '\\(F_{\\text{res}}=0\\Rightarrow'),
    ('\\(\\sum F=0\\)', RES0),
    ('\\(\\sum\\vec F=\\vec 0\\Leftrightarrow', '\\(F_{\\text{res}}=0\\Leftrightarrow'),
    ('\\(\\sum\\vec F=m\\vec a\\)', '\\(F_{\\text{res}}=ma\\)'),
    ('\\(\\sum\\vec F=0\\)', RES0),
    ('\\[\\sum\\vec F=\\vec 0\\]', '\\[F_{\\text{res}}=0\\]'),
    ('&\\sum\\vec F=\\vec 0\\\\', '&F_{\\text{res}}=0\\\\'),
    ('&\\sum F_x=-F_{\\text{fr}}', '&F_{\\text{res}}=-F_{\\text{fr}}'),
    ('\\(F_{\\text{res}}=\\sum F\\)', '\\(F_{\\text{res}}=F_1+F_2+\\ldots\\)'),
    ('\\(R_x=\\sum F_x\\) och \\(R_y=\\sum F_y\\)',
     'lägg ihop x-komposanterna till \\(R_x\\) och y-komposanterna till \\(R_y\\)'),
    ('\\(F_{Rx}=\\sum F_x\\) och \\(F_{Ry}=\\sum F_y\\)',
     'lägg ihop x-komposanterna till \\(F_{Rx}\\) och y-komposanterna till \\(F_{Ry}\\)'),
    ('\\(s_x=\\sum s_x\\) och \\(s_y=\\sum s_y\\)',
     'lägg ihop x-komposanterna till \\(s_x\\) och y-komposanterna till \\(s_y\\)'),
    ('<strong>Svar:</strong> ΣF = ma.', '<strong>Svar:</strong> \\(F_{\\text{res}}=ma\\).'),
    # övrigt
    ('\\(\\bar t=\\sum t_i/N\\)', '\\(\\bar t=\\dfrac{t_1+t_2+\\ldots+t_N}{N}\\)'),
    ('\\(s=h_0+2\\sum h_0r^n\\)', '\\(s=h_0+2(h_0r+h_0r^2+\\ldots)\\)'),
    ('+\\sum P_{\\text{förlust}}\\)', '+P_{\\text{förluster}}\\)'),
    ('\\(\\Delta E_p=mg\\sum\\Delta h\\)', '\\(\\Delta E_p=mg\\cdot\\Delta h_{\\text{tot}}\\)'),
    ('\\[\\sum\\Delta h=', '\\[\\Delta h_{\\text{tot}}='),
    ('\\(1/R_{ers}=\\sum 1/R_i\\)', '\\(\\dfrac{1}{R_{ers}}=\\dfrac{1}{R_1}+\\dfrac{1}{R_2}+\\ldots\\)'),
    ('\\[\\sum|F|=101300', '\\[F_{\\text{tot}}=101300'),
]


def main():
    raw = open(BANK, encoding='utf-8', newline='').read()
    raw = ersatt_i_objekt(raw, '4.317', T_4317_GAMMAL, T_4317)
    a, b = objekt_span(raw, '4.317')
    gammalt_s = json.loads('{' + raw[a:b].strip().lstrip('{') + '}')['s']
    raw = ersatt_i_objekt(raw, '4.317', gammalt_s, S_4317)
    raw = ersatt_i_objekt(raw, '4.317', L_4317_GAMMAL, L_4317)
    raw = satt_falt(raw, '4.317', 'svarVardesiffror', '4', '2')

    raw = ersatt_i_objekt(raw, '4.316', T_4316_GAMMAL, T_4316)
    a, b = objekt_span(raw, '4.316')
    gammalt_s = json.loads('{' + raw[a:b].strip().lstrip('{') + '}')['s']
    raw = ersatt_i_objekt(raw, '4.316', gammalt_s, S_4316)
    raw = ersatt_i_objekt(raw, '4.316', L_4316_GAMMAL, L_4316)

    for old, new, antal in LIKNANDE:
        raw, _ = ersatt(raw, old, new, antal)

    for old, new in SUMMOR:
        raw, k = ersatt(raw, old, new)
        print(f'{k:4d}  {old[:70]}')
    kvar = raw.count('\\\\sum')
    print('kvar \\sum:', kvar)
    if kvar:
        raise SystemExit('Summatecken finns kvar')
    open(BANK, 'w', encoding='utf-8', newline='').write(raw)


if __name__ == '__main__':
    main()
