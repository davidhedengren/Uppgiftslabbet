"""Ma4, Avläsa och rita i det komplexa talplanet. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade nästan bara ”Beskriv mängden |z − c| = r”. Här: en cirkelskiva i en figur (flerval), avståndet från en
fyr till en båt på en karta, om båten ser fyrens ljus (flerval), gränsen mellan två mobilmaster, radien för en
cirkel genom origo, en ring kring 2i (flerval), var en cirkel skär den imaginära axeln och en cirkel som flyttas
(flerval).
"""
import math

from .figurer import BLA, INK, ROD, graf, kant, linje, text
from .fy2_langdkontraktion import pil
from .hjalp import Alt, M, Mangd, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 5, ['2c'], 'avlasa_rita'
IDPREFIX = 4  # området ligger i kapitel 5 men har id:n 4.x
ORT = 'Ortslinjer och områden i komplexa talplanet'
TOLKA = 'Tolka ortslinjer och områden i figurer'
ABS = 'Absolutbelopp: \\(|a+bi|=\\sqrt{a^2+b^2}\\)'
SKUGGA = '#cfe0f2'

nara(abs(complex(7, 10) - complex(1, 2)), 10)
nara(abs(complex(1, 4) - complex(-1, 2)), math.sqrt(8))
nara(abs(complex(3, -4)), 5)
for b in (4, -4):
    nara(abs(complex(0, b) - 3), 5)


# ------------------------------------------------------------------ figurer
def plan(x0, x1, y0, y1, extra, etikett, xt=None, yt=None, w=360, steg=1):
    """Komplext talplan med samma skala på båda axlarna."""
    l, r, t, b = 40, 26, 24, 30
    s = (w - l - r) / (x1 - x0)
    h = round(s * (y1 - y0)) + t + b

    def namn(v, i=False):
        tal = str(v).replace('-', '−')
        return (tal + 'i' if v not in (1, -1) else tal[:-1] + 'i') if i else tal
    if xt is None:
        xt = [(v, namn(v)) for v in range(math.ceil(x0), math.floor(x1) + 1, steg) if v != 0]
    if yt is None:
        yt = [(v, namn(v, True)) for v in range(math.ceil(y0), math.floor(y1) + 1, steg) if v != 0]
    return graf(w, h, x0, x1, y0, y1, [], xt, yt, xnamn='Re', ynamn='Im', marg=(l, r, t, b), etikett=etikett, extra=extra)


def cirkel(X, Y, a, b, r, farg=BLA, fyll=None, streck=None, w=2.4):
    rp = X(a + r) - X(a)
    f = f'fill="{fyll}" fill-opacity="0.55"' if fyll else 'fill="none"'
    d = f' stroke-dasharray="{streck}"' if streck else ''
    return f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="{rp:.1f}" {f} stroke="{farg}" stroke-width="{w}"{d}/>'


def prick(X, Y, a, b, namn, dx=8, dy=-8, farg=INK, anchor='start'):
    return f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="4.5" fill="{farg}"/>' + text(X(a) + dx, Y(b) + dy, namn, 14, anchor, farg, True)


def fig_skiva():
    return plan(-5, 5, -5, 5, lambda X, Y: cirkel(X, Y, 0, 0, 4, BLA, SKUGGA), 'En skuggad cirkelskiva med medelpunkt i origo och radien 4. Randen hör till området.', steg=2)


def fig_fyr():
    return plan(-1, 9, -1, 11, lambda X, Y: prick(X, Y, 1, 2, 'fyr 1 + 2i', 8, 16, ROD) + prick(X, Y, 7, 10, 'båt 7 + 10i', -8, -10, BLA, 'end'),
                'En fyr i punkten 1 + 2i och en segelbåt i punkten 7 + 10i. Varje ruta är 1 kilometer.', steg=2)


def fig_ljus():
    return plan(-5, 3, -2, 6, lambda X, Y: cirkel(X, Y, -1, 2, 3, ROD, None, '6 4', 1.8) + prick(X, Y, -1, 2, 'fyr', -8, 16, ROD, 'end')
                + prick(X, Y, 1, 4, 'båt 1 + 4i', 8, -8, BLA),
                'En fyr i punkten −1 + 2i med en streckad cirkel med radien 3 och en båt i punkten 1 + 4i.')


def fig_master():
    def extra(X, Y):
        def mast(a):
            x, y = X(a), Y(0)
            return (f'<path d="M{x - 9:.1f} {y:.1f} L{x:.1f} {y - 34:.1f} L{x + 9:.1f} {y:.1f}" fill="none" stroke="{ROD}" stroke-width="2.4"/>'
                    + f'<circle cx="{x:.1f}" cy="{y - 34:.1f}" r="4" fill="{ROD}"/>')
        return mast(2) + mast(6) + text(X(2), Y(0) - 46, 'mast A', 13, fill=ROD, bold=True) + text(X(6), Y(0) - 46, 'mast B', 13, fill=ROD, bold=True)
    return plan(-1, 9, -3, 4, extra, 'Två mobilmaster på den reella axeln, mast A i punkten 2 och mast B i punkten 6.')


def fig_genom_origo():
    def extra(X, Y):
        return (cirkel(X, Y, 3, -4, 5, BLA) + prick(X, Y, 3, -4, '3 − 4i', 8, 16, BLA)
                + f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="4.5" fill="{ROD}"/>')
    return plan(-3, 9, -10, 2, extra, 'En cirkel med medelpunkten 3 − 4i som går genom origo.', steg=2)


def _fig_ring():
    def extra(X, Y):
        rp3, rp1 = X(3) - X(0), X(1) - X(0)
        cx, cy = X(0), Y(2)
        ring = (f'<path d="M{cx - rp3:.1f} {cy:.1f} a{rp3:.1f} {rp3:.1f} 0 1 0 {2 * rp3:.1f} 0 a{rp3:.1f} {rp3:.1f} 0 1 0 {-2 * rp3:.1f} 0 Z '
                f'M{cx - rp1:.1f} {cy:.1f} a{rp1:.1f} {rp1:.1f} 0 1 1 {2 * rp1:.1f} 0 a{rp1:.1f} {rp1:.1f} 0 1 1 {-2 * rp1:.1f} 0 Z" '
                f'fill="{SKUGGA}" fill-opacity="0.6" fill-rule="evenodd" stroke="none"/>')
        return ring + cirkel(X, Y, 0, 2, 3, BLA) + cirkel(X, Y, 0, 2, 1, BLA) + f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.5" fill="{INK}"/>'
    return plan(-4, 4, -2, 6, extra, 'Ett skuggat ringformat område mellan två cirklar med medelpunkten 2i och radierna 1 och 3. Båda cirklarna hör till området.')


def fig_ring():
    # Vit kant: kurvan eller linjen går genom etiketterna (kvalitetsrapporten 2026-12-15).
    return kant(_fig_ring(), ['−i', 'i', '5i'])


def fig_skar():
    def extra(X, Y):
        return (cirkel(X, Y, 3, 0, 5, BLA) + f'<circle cx="{X(3):.1f}" cy="{Y(0):.1f}" r="3.5" fill="{INK}"/>'
                + prick(X, Y, 0, 4, 'P', 8, -8, ROD) + prick(X, Y, 0, -4, 'Q', 8, 18, ROD))
    return plan(-3, 9, -6, 6, extra, 'Cirkeln med medelpunkten 3 och radien 5. Den skär den imaginära axeln i punkterna P och Q.',
                xt=[(3, '3')], yt=[])


def _fig_flytt():
    def extra(X, Y):
        return (cirkel(X, Y, 0, 0, 2, INK, None, '6 4', 1.6) + cirkel(X, Y, -1, 3, 2, BLA)
                + pil((X(0), Y(0)), (X(-1) + 4, Y(3) + 10), ROD, 1.8) + f'<circle cx="{X(-1):.1f}" cy="{Y(3):.1f}" r="3.5" fill="{BLA}"/>'
                + text(X(-1) - 8, Y(3) - 8, '−1 + 3i', 13, 'end', BLA, True))
    return plan(-5, 3, -3, 6, extra, 'Den streckade cirkeln |z| = 2 flyttas så att medelpunkten hamnar i −1 + 3i. Den flyttade cirkeln är heldragen.')


def fig_flytt():
    # Vit kant: kurvan eller linjen går genom etiketterna (kvalitetsrapporten 2026-12-15).
    return kant(_fig_flytt(), ['−2', '−2i'])


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('en skuggad cirkelskiva kring origo', TOLKA,
      '<p>Figuren visar ett skuggat område i det komplexa talplanet. Cirkeln hör till området.</p>{FIG}<p>Vilket villkor beskriver området?</p>',
      Alt([('\\(|z|\\le4\\)', True, 'Alla punkter i skivan ligger högst 4 från origo.'),
           ('\\(|z|=4\\)', False, 'Det är bara cirkeln, inte området innanför den.'),
           ('\\(|z|\\ge4\\)', False, 'Det är cirkeln och allt utanför den.'),
           ('\\(|z-4|\\le4\\)', False, 'Det är en skiva med medelpunkten 4, men här ligger medelpunkten i origo.')]),
      [S('\\(|z|\\) är avståndet från \\(z\\) till origo', P('Skivan har medelpunkten 0 och radien 4.')),
       S('Cirkeln och området innanför: \\(|z|\\le r\\)', P('Punkterna i området ligger högst 4 från origo, och cirkeln är med.'), M('|z|\\le4'))],
      'Området beskrivs av \\(|z|\\le4\\).', 'Hur långt från origo ligger punkterna i det skuggade området?', 1,
      fig_skiva(), raknare=False, formaga=('begrepp',)),
    U('avståndet från en fyr till en båt', ORT,
      '<p>På en karta är varje ruta 1 km. En fyr står i punkten \\(1+2i\\) och en segelbåt ligger i punkten \\(7+10i\\).</p>{FIG}'
      '<p>Hur långt från fyren är båten?</p>',
      Num(10, 'km'),
      [S('Avståndet mellan två punkter: \\(|z_1-z_2|\\)', M('|(7+10i)-(1+2i)|=|6+8i|')),
       S(ABS, M('|6+8i|=\\sqrt{6^2+8^2}=\\sqrt{100}=10'))],
      'Båten är 10 km från fyren.', 'Hur skriver du avståndet mellan två komplexa tal med absolutbelopp?', 1,
      fig_fyr(), raknare=False, formaga=('procedur',)),
    U('ser båten fyrens ljus', ORT,
      '<p>En fyr står i punkten \\(-1+2i\\) på en karta där varje ruta är 1 km. Ljuset syns på högst 3 km avstånd. '
      'En båt ligger i punkten \\(1+4i\\).</p>{FIG}<p>Ser båten fyrens ljus?</p>',
      Alt([('Ja, avståndet är ungefär 2,8 km.', True, '\\(|2+2i|=\\sqrt8\\approx2{,}8\\), som är mindre än 3.'),
           ('Nej, avståndet är 4 km.', False, 'Avståndet är inte summan av skillnaderna 2 och 2. Använd Pythagoras sats.'),
           ('Nej, avståndet är 6 km.', False, 'Det blir så om man räknar med punkten \\(1-2i\\). Fyren står i \\(-1+2i\\).'),
           ('Det går inte att avgöra utan att mäta i figuren.', False, 'Avståndet kan räknas med absolutbeloppet.')]),
      [S('Ljuset syns i området \\(|z-(-1+2i)|\\le3\\)', P('Båten ser ljuset om avståndet till fyren är högst 3 km.')),
       S('Avståndet: \\(|z_1-z_2|\\)', M('(1+4i)-(-1+2i)=2+2i')),
       S(ABS, M('|2+2i|=\\sqrt{2^2+2^2}=\\sqrt8\\approx2{,}8'), P('Avståndet är mindre än 3 km, så båten ligger innanför cirkeln.'))],
      'Ja, båten ser ljuset. Avståndet är ungefär 2,8 km.', 'Räkna avståndet mellan båten och fyren och jämför med 3 km.', 2,
      fig_ljus(), raknare=True, formaga=('procedur', 'modellering')),
    U('gränsen mellan två mobilmaster', ORT,
      '<p>Två mobilmaster står i punkterna 2 och 6 i det komplexa talplanet. Punkterna \\(z\\) som ligger lika långt från båda masterna '
      'uppfyller</p><p>\\[|z-2|=|z-6|.\\]</p>{FIG}<p>Punkterna bildar en linje. Vilken realdel har punkterna på linjen?</p>',
      Num(4),
      [S('\\(|z-a|\\) är avståndet från \\(z\\) till punkten \\(a\\)', P('Villkoret säger att \\(z\\) ligger lika långt från 2 som från 6.')),
       S('Lika långt från två punkter: mittpunktsnormalen',
         P('Punkterna ligger på den linje som går genom mittpunkten mellan 2 och 6 och är vinkelrät mot den reella axeln.'),
         M('\\operatorname{Re}z=\\frac{2+6}{2}=4')),
       S('Kontroll med punkten \\(4+3i\\)', M('|4+3i-2|=|2+3i|=\\sqrt{13}'), M('|4+3i-6|=|-2+3i|=\\sqrt{13}'))],
      'Alla punkter på linjen har realdelen 4.', 'Vad betyder \\(|z-2|\\) och \\(|z-6|\\) som avstånd? Var ligger punkterna som har lika långt till båda?', 2,
      fig_master(), raknare=False, formaga=('begrepp', 'procedur'), kg='Svara med ett tal.'),
    U('radien för en cirkel genom origo', ORT,
      '<p>En cirkel i det komplexa talplanet har medelpunkten \\(3-4i\\) och går genom origo.</p>{FIG}<p>Bestäm cirkelns radie.</p>',
      Num(5),
      [S('Radien är avståndet från medelpunkten till origo: \\(r=|3-4i|\\)', P('Origo ligger på cirkeln.')),
       S(ABS, M('r=\\sqrt{3^2+(-4)^2}=\\sqrt{25}=5'), P('Cirkeln beskrivs alltså av \\(|z-(3-4i)|=5\\).'))],
      'Radien är 5.', 'Origo ligger på cirkeln. Vilket avstånd är då radien?', 1,
      fig_genom_origo(), raknare=False, formaga=('procedur',)),
    U('en ring kring 2i', TOLKA,
      '<p>Figuren visar ett ringformat område mellan två cirklar. Båda cirklarna hör till området.</p>{FIG}<p>Vilket villkor beskriver området?</p>',
      Alt([('\\(1\\le|z-2i|\\le3\\)', True, 'Punkterna ligger minst 1 och högst 3 från medelpunkten \\(2i\\).'),
           ('\\(1\\le|z+2i|\\le3\\)', False, 'Det är en ring kring \\(-2i\\). Medelpunkten här ligger i \\(2i\\).'),
           ('\\(|z-2i|\\le3\\)', False, 'Det är hela skivan. Hålet i mitten saknas.'),
           ('\\(1\\le|z|\\le3\\)', False, 'Det är en ring kring origo, men här ligger medelpunkten i \\(2i\\).')]),
      [S('Cirkel med medelpunkt \\(c\\) och radie \\(r\\): \\(|z-c|=r\\)', P('Båda cirklarna har medelpunkten \\(2i\\). Radierna är 1 och 3.')),
       S('Området mellan cirklarna', P('Punkterna i ringen ligger minst 1 och högst 3 från \\(2i\\), och cirklarna är med.'), M('1\\le|z-2i|\\le3'))],
      'Området beskrivs av \\(1\\le|z-2i|\\le3\\).', 'Var ligger medelpunkten? Hur långt från den ligger punkterna i ringen?', 2,
      fig_ring(), raknare=False, formaga=('begrepp',)),
    U('där en cirkel skär den imaginära axeln', ORT,
      '<p>Cirkeln \\(|z-3|=5\\) skär den imaginära axeln i punkterna \\(P\\) och \\(Q\\).</p>{FIG}<p>Bestäm imaginärdelarna för \\(P\\) och \\(Q\\).</p>',
      Mangd([Num(4), Num(-4)], ['Im P', 'Im Q']),
      [S('Punkter på den imaginära axeln: \\(z=bi\\)', P('Realdelen är 0.')),
       S(ABS, M('|bi-3|=|-3+bi|=\\sqrt{3^2+b^2}')),
       S('Sätt avståndet lika med radien 5', M('\\sqrt{9+b^2}=5'), M('9+b^2=25\\ \\Rightarrow\\ b^2=16\\ \\Rightarrow\\ b=\\pm4'),
         P('Punkterna är \\(4i\\) och \\(-4i\\).'))],
      'Imaginärdelarna är 4 och −4.', 'En punkt på den imaginära axeln skrivs \\(bi\\). Vilket avstånd har den till 3?', 2,
      fig_skar(), raknare=False, formaga=('procedur',)),
    U('en cirkel som flyttas', TOLKA,
      '<p>Cirkeln \\(|z|=2\\) flyttas så att medelpunkten hamnar i \\(-1+3i\\). Radien är densamma.</p>{FIG}'
      '<p>Vilket villkor beskriver den flyttade cirkeln?</p>',
      Alt([('\\(|z+1-3i|=2\\)', True, 'Det är \\(|z-(-1+3i)|=2\\), en cirkel med medelpunkten \\(-1+3i\\) och radien 2.'),
           ('\\(|z-1+3i|=2\\)', False, 'Det är \\(|z-(1-3i)|=2\\), med medelpunkten \\(1-3i\\).'),
           ('\\(|z+1-3i|=4\\)', False, 'Radien ska vara 2, inte \\(2^2\\).'),
           ('\\(|z|=2+\\sqrt{10}\\)', False, 'Det är fortfarande en cirkel kring origo. Medelpunkten måste flyttas.')]),
      [S('Cirkel med medelpunkt \\(c\\) och radie \\(r\\): \\(|z-c|=r\\)', M('|z-(-1+3i)|=2')),
       S('Lös upp parentesen', M('|z+1-3i|=2'), P('Ett plustecken framför 1 betyder att medelpunkten har realdelen −1.'))],
      'Den flyttade cirkeln är \\(|z+1-3i|=2\\).', 'Skriv först villkoret som \\(|z-c|=r\\). Vilket tal är \\(c\\)?', 2,
      fig_flytt(), raknare=False, formaga=('begrepp', 'procedur')),
]
