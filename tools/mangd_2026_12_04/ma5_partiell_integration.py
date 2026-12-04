"""Ma5, Partiell integration. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade inga kort på nivå 1, och nivå 2 var nästan bara ”Bestäm ∫ x·eᵏˣ dx”. Här: välja vilken faktor som ska
deriveras (två flerval), fylla i integralen som återstår efter ett steg, läkemedelskoncentration och AUC, kontroll
genom derivering (flerval), sträckan ur en hastighet t·sin t, arean under ln x och att bestämma konstanterna i
(ax + b)eˣ genom derivering.
Formeln skrivs som i banken: ∫u·v′ dx = u·v − ∫u′·v dx.
"""
import math

from .figurer import BLA, INK, text
from .hjalp import Alt, Flera, M, Num, P, S, U, nara
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402
from .ma4_areor_mellan_kurvor import integral, med_skugga

BANK, KAP, KURS, OMR = 'uppgiftermatf1.js', 3, None, 'partiell_integration'
F = 'Partiell integration'
PI = "Partiell integration: \\(\\int u\\,v'\\,dx=uv-\\int u'\\,v\\,dx\\)"

AUC = 8 - 40 * math.exp(-4)
nara(integral(lambda t: 8 * t * math.exp(-t), 0, 4), AUC, 1e-6)
nara(integral(lambda t: t * math.sin(t), 0, math.pi), math.pi, 1e-6)
nara(integral(math.log, 1, math.e ** 2), math.e ** 2 + 1, 1e-5)


def deriv(F_, x, h=1e-6):
    return (F_(x + h) - F_(x - h)) / (2 * h)


for x in (0.3, 1.1, 2.0):
    nara(deriv(lambda t: -(t / 2 + 0.25) * math.exp(-2 * t), x), x * math.exp(-2 * x), 1e-6)
    nara(deriv(lambda t: (t - 1) * math.exp(t), x), x * math.exp(x), 1e-6)


# ------------------------------------------------------------------ figurer
def fig_lakemedel():
    def extra(X, Y):
        return text(X(1.8), Y(1.2), 'AUC', 15, 'middle', INK, True)
    return med_skugga(400, 230, 0, 6.2, 0, 3.4, [(lambda t: 8 * t * math.exp(-t), BLA)], [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5'), (6, '6')],
                      [(1, '1'), (2, '2'), (3, '3')], lambda t: 8 * t * math.exp(-t), lambda t: 0, 0, 4,
                      'Koncentrationen c(t) = 8t·e upphöjt till minus t i milligram per liter under sex timmar. Arean under kurvan från 0 till 4 timmar är skuggad.',
                      xnamn='t (h)', ynamn='c (mg/l)', extra2=extra, marg=(44, 30, 24, 34))


def fig_hastighet():
    return med_skugga(400, 220, 0, 3.6, 0, 2.2, [(lambda t: t * math.sin(t) if t <= math.pi else None, BLA)], [(1, '1'), (2, '2'), (math.pi, 'π')],
                      [(1, '1'), (2, '2')], lambda t: t * math.sin(t), lambda t: 0, 0, math.pi,
                      'Hastigheten v(t) = t·sin t i meter per sekund från t = 0 till t = π sekunder. Området under grafen är skuggat.',
                      xnamn='t (s)', ynamn='v (m/s)', marg=(44, 34, 24, 34))


def fig_ln():
    def extra(X, Y):
        return text(X(3), Y(1.75), 'y = ln x', 14, 'middle', BLA, True)
    return med_skugga(400, 220, 0, 8.4, -0.6, 2.6, [(lambda x: math.log(x) if x > 0.56 else None, BLA)], [(1, '1'), (2, '2'), (4, '4'), (math.e ** 2, 'e²')],
                      [(1, '1'), (2, '2')], lambda x: math.log(x), lambda x: 0, 1, math.e ** 2,
                      'Grafen till y = ln x. Området mellan grafen och x-axeln från x = 1 till x = e² är skuggat.', extra2=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('vilken faktor som ska deriveras i x·e³ˣ', F,
      "<p>Integralen \\(\\displaystyle\\int xe^{3x}\\,dx\\) ska beräknas med partiell integration, \\(\\displaystyle\\int u\\,v'\\,dx=uv-\\int u'\\,v\\,dx\\).</p>"
      '<p>Vilket val av \\(u\\) och \\(v\'\\) är lämpligt?</p>',
      Alt([("\\(u=x\\) och \\(v'=e^{3x}\\)", True, 'När \\(x\\) deriveras blir det 1, och \\(e^{3x}\\) är lätt att integrera.'),
           ("\\(u=e^{3x}\\) och \\(v'=x\\)", False, 'Då blir \\(v=\\dfrac{x^2}{2}\\), och den nya integralen blir svårare än den första.'),
           ("\\(u=xe^{3x}\\) och \\(v'=1\\)", False, 'Då måste man derivera hela produkten, och integralen som återstår blir inte enklare.'),
           ("\\(u=3x\\) och \\(v'=e^{x}\\)", False, 'Produkten \\(3x\\cdot e^x\\) är inte samma funktion som \\(xe^{3x}\\).')]),
      [S(PI, P('Välj \\(u\\) så att \\(u\'\\) blir enklare, och \\(v\'\\) så att den går lätt att integrera.')),
       S("Derivera \\(x\\), integrera \\(e^{3x}\\)", M("u=x,\\quad u'=1"), M("v'=e^{3x},\\quad v=\\frac{e^{3x}}{3}"),
         P('Integralen som återstår, \\(\\displaystyle\\int\\frac{e^{3x}}{3}\\,dx\\), är enkel.'))],
      "\\(u=x\\) och \\(v'=e^{3x}\\).", 'Vilken av faktorerna blir enklare när den deriveras?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('vilken faktor som ska deriveras i x·ln x', F,
      "<p>Integralen \\(\\displaystyle\\int x\\ln x\\,dx\\), där \\(x&gt;0\\), ska beräknas med partiell integration.</p>"
      '<p>Vilket val av \\(u\\) och \\(v\'\\) är lämpligt?</p>',
      Alt([("\\(u=\\ln x\\) och \\(v'=x\\)", True, 'Derivatan av \\(\\ln x\\) är \\(\\dfrac1x\\), och den tar ut \\(x\\) i den nya integralen.'),
           ("\\(u=x\\) och \\(v'=\\ln x\\)", False, 'Då måste man integrera \\(\\ln x\\), och det är svårare än uppgiften själv.'),
           ("\\(u=x\\ln x\\) och \\(v'=1\\)", False, 'Den nya integralen innehåller fortfarande \\(\\ln x\\) och blir inte enklare.'),
           ('Partiell integration fungerar inte här.', False, 'Det fungerar, men \\(\\ln x\\) ska deriveras och inte integreras.')]),
      [S(PI, P('\\(\\ln x\\) har ingen enkel primitiv funktion i kursen, men derivatan är enkel.')),
       S('Derivera \\(\\ln x\\), integrera \\(x\\)', M("u=\\ln x,\\quad u'=\\frac1x"), M("v'=x,\\quad v=\\frac{x^2}{2}"),
         M("\\int u'\\,v\\,dx=\\int\\frac1x\\cdot\\frac{x^2}{2}\\,dx=\\int\\frac x2\\,dx"))],
      "\\(u=\\ln x\\) och \\(v'=x\\).", 'Vilken av faktorerna går inte lätt att integrera?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('integralen som återstår efter ett steg', F,
      '<p>En elev beräknar \\(\\displaystyle\\int x\\cos x\\,dx\\) med partiell integration och har kommit så här långt:</p>'
      '<p>\\[\\int x\\cos x\\,dx=x\\sin x-\\int\\boxed{\\phantom{xx}}\\,dx\\]</p><p>Vilken funktion ska stå i rutan?</p>',
      Expr('sin(x)'),
      [S(PI, M("u=x,\\quad u'=1"), M("v'=\\cos x,\\quad v=\\sin x")),
       S("Integralen som återstår är \\(\\displaystyle\\int u'\\,v\\,dx\\)", M("u'\\,v=1\\cdot\\sin x=\\sin x")),
       S('Så slutar lösningen', M('\\int x\\cos x\\,dx=x\\sin x+\\cos x+C'))],
      'I rutan ska det stå \\(\\sin x\\).', "Vad blir \\(u'\\) och \\(v\\) när \\(u=x\\) och \\(v'=\\cos x\\)?", 1,
      None, raknare=False, formaga=('procedur',), kg='Skriv funktionen, till exempel 2x.'),
    U('läkemedel i blodet och arean under kurvan', F,
      '<p>Koncentrationen av ett läkemedel i blodet är \\(c(t)=8te^{-t}\\) mg/l, där \\(t\\) är tiden i timmar efter att tabletten togs. '
      'Arean under kurvan (AUC) är ett mått på hur mycket läkemedel kroppen har tagit upp.</p>{FIG}'
      '<p>Beräkna \\(\\displaystyle\\int_0^4 8te^{-t}\\,dt\\).</p>',
      Num(AUC, None, 0.005),
      [S(PI, M("u=8t,\\quad u'=8"), M("v'=e^{-t},\\quad v=-e^{-t}")),
       S('Partiell integration ger en primitiv funktion', M('\\int8te^{-t}\\,dt=-8te^{-t}+\\int8e^{-t}\\,dt'), M('=-8te^{-t}-8e^{-t}=-8(t+1)e^{-t}')),
       S('Sätt in gränserna 0 och 4', M('\\big[-8(t+1)e^{-t}\\big]_0^4=-40e^{-4}+8'), M('8-40e^{-4}\\approx7{,}27'),
         P('Enheten är mg·h/l.'))],
      'Integralen är \\(8-40e^{-4}\\approx7{,}27\\).', 'Derivera faktorn \\(8t\\) och integrera \\(e^{-t}\\).', 2,
      fig_lakemedel(), raknare=True, formaga=('procedur', 'modellering'), kg='Avrunda till två decimaler.'),
    U('kontrollera en primitiv funktion genom derivering', F,
      '<p>Vilken av funktionerna är en primitiv funktion till \\(f(x)=xe^{-2x}\\)?</p>',
      Alt([('\\(F(x)=-\\left(\\dfrac x2+\\dfrac14\\right)e^{-2x}\\)', True, 'Derivatan blir \\(xe^{-2x}\\).'),
           ('\\(F(x)=-\\dfrac x2e^{-2x}\\)', False, 'Derivatan blir \\(\\left(x-\\tfrac12\\right)e^{-2x}\\). Termen \\(-\\tfrac14e^{-2x}\\) saknas.'),
           ('\\(F(x)=\\dfrac{x^2}{2}e^{-2x}\\)', False, 'Man kan inte integrera faktorerna var för sig. Derivatan blir \\((x-x^2)e^{-2x}\\).'),
           ('\\(F(x)=\\left(\\dfrac x2+\\dfrac14\\right)e^{-2x}\\)', False, 'Tecknet är fel. Derivatan blir \\(-xe^{-2x}\\).')]),
      [S("Produktregeln: \\((gh)'=g'h+gh'\\)", P('Derivera förslaget och jämför med \\(f(x)\\).')),
       S('Derivera \\(F(x)=-\\left(\\dfrac x2+\\dfrac14\\right)e^{-2x}\\)',
         M("F'(x)=-\\frac12e^{-2x}+2\\left(\\frac x2+\\frac14\\right)e^{-2x}"), M("F'(x)=\\left(-\\frac12+x+\\frac12\\right)e^{-2x}=xe^{-2x}"))],
      'Den rätta är \\(F(x)=-\\left(\\dfrac x2+\\dfrac14\\right)e^{-2x}\\).', 'Derivera alternativen med produktregeln. Vilket ger \\(xe^{-2x}\\)?', 2,
      None, raknare=False, formaga=('procedur', 'resonemang')),
    U('sträckan ur hastigheten t·sin t', F,
      '<p>En partikel rör sig med hastigheten \\(v(t)=t\\sin t\\) m/s, där \\(t\\) är tiden i sekunder.</p>{FIG}'
      '<p>Hur lång sträcka rör sig partikeln från \\(t=0\\) till \\(t=\\pi\\)?</p>',
      Num(math.pi, 'm', 0.005),
      [S('Sträckan är arean under hastighetsgrafen: \\(s=\\displaystyle\\int_0^{\\pi}t\\sin t\\,dt\\)', P('Hastigheten är positiv i hela intervallet.')),
       S(PI, M("u=t,\\quad u'=1"), M("v'=\\sin t,\\quad v=-\\cos t"), M('\\int t\\sin t\\,dt=-t\\cos t+\\int\\cos t\\,dt'), M('=-t\\cos t+\\sin t')),
       S('Sätt in gränserna 0 och \\(\\pi\\)', M('\\big[-t\\cos t+\\sin t\\big]_0^{\\pi}=-\\pi\\cos\\pi+\\sin\\pi-0'), M('=-\\pi\\cdot(-1)+0=\\pi'))],
      'Partikeln rör sig \\(\\pi\\approx3{,}14\\) m.', 'Sträckan är arean under hastighetsgrafen. Vilken faktor ska deriveras?', 2,
      fig_hastighet(), raknare=True, formaga=('procedur', 'modellering'), kg='Svara exakt eller med två decimaler.'),
    U('arean under ln x', F,
      '<p>Bestäm arean av området mellan kurvan \\(y=\\ln x\\) och x-axeln från \\(x=1\\) till \\(x=e^2\\).</p>{FIG}',
      Expr('e^2+1'),
      [S(PI + ' med \\(v\'=1\\)', M("u=\\ln x,\\quad u'=\\frac1x"), M("v'=1,\\quad v=x"),
         M('\\int\\ln x\\,dx=x\\ln x-\\int x\\cdot\\frac1x\\,dx'), M('=x\\ln x-x')),
       S('Sätt in gränserna 1 och \\(e^2\\)', M('\\big[x\\ln x-x\\big]_1^{e^2}=(e^2\\cdot2-e^2)-(0-1)'), M('=e^2+1\\approx8{,}39'))],
      'Arean är \\(e^2+1\\approx8{,}39\\) areaenheter.', 'Skriv \\(\\ln x\\) som \\(1\\cdot\\ln x\\) och derivera \\(\\ln x\\).', 2,
      fig_ln(), raknare=True, formaga=('procedur',), kg='Svara exakt.'),
    U('konstanterna i (ax + b)eˣ', F,
      '<p>Funktionen \\(F(x)=(ax+b)e^x\\) är en primitiv funktion till \\(f(x)=xe^x\\).</p><p>Bestäm konstanterna \\(a\\) och \\(b\\).</p>',
      Flera([Num(1), Num(-1)], ['a', 'b']),
      [S("Produktregeln: \\((gh)'=g'h+gh'\\)", M("F'(x)=ae^x+(ax+b)e^x"), M('=(ax+a+b)e^x')),
       S("Jämför \\(F'(x)\\) med \\(f(x)=xe^x\\)", P('Koefficienterna framför \\(x\\) och de konstanta termerna måste stämma.'),
         M('a=1,\\qquad a+b=0\\ \\Rightarrow\\ b=-1')),
       S('Samma svar med partiell integration', M('\\int xe^x\\,dx=xe^x-\\int e^x\\,dx'), M('=(x-1)e^x+C'))],
      '\\(a=1\\) och \\(b=-1\\).', "Derivera \\(F(x)\\) med produktregeln och jämför med \\(xe^x\\).", 2,
      None, raknare=False, formaga=('procedur', 'resonemang')),
]
