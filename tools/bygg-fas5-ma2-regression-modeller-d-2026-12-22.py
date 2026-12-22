r"""Kvalitetslyft fas 5, Ma2c: regressionsanalys med olika modeller, fjärde delen 2.769–2.907 (15 uppgifter, 2026-12-22).

Förut:
- Facit var ett eller två stycken utan rubriker, med ”ungefär” och ”alltså”.
- 2.777 sa ”Det kallas att extrapolera”, och felkommentaren sa ”Extrapolation”. Begreppet används inte
  (användarbeslut 2026-10-22).
- 2.769 bad om kvadratisk regression ”på räknaren” (QuadReg), men uppgiften tillät inte GeoGebra.

Nu:
- Facit har numrerade steg, och rubriken säger vad som avgör valet, till exempel ”Kvoten är nästan densamma: cirka
  \(1{,}6\)” eller ”\(R^2\) nära \(1\)”.
- Flervalens felkommentarer har ”nästan” och ”cirka” i stället för ”ungefär”.
- 2.769 löses i GeoGebra med <code>RegPoly</code> och har nu `geogebra: true`, enligt verktygsregeln att regression
  görs i GeoGebra (användarbeslut 2026-10-14).
- GeoGebraguiden med bilder i 2.773 står kvar och är bara rättad riktat. Rubriken ”Avrunda …” heter ”\(k\) och \(m\)
  med en decimal”, värdena står på var sin rad, och ”ungefär” heter ”cirka”.

Regressionerna är kontrollräknade:
- 2.769: \(-9{,}37x^2+4633x-443\,200\), toppen vid \(x\approx247\)
- 2.773: \(3{,}97x+52{,}01\)
- 2.774 och 2.775: \(3{,}00\cdot1{,}40^x\) och \(y(8)\approx44{,}6\)

Kör: python3 tools/bygg-fas5-ma2-regression-modeller-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'regressionsanalys_olika_modeller'


def byt_t(g, *par):
    t = g['t']
    for gammal, ny in par:
        assert t.count(gammal) == 1, (g['id'], gammal)
        t = t.replace(gammal, ny)
    return t


def alt(g, *par):
    """Byt ord i flervalens kommentarer; varje par ska träffa exakt en kommentar."""
    ut = [dict(d) for d in g['alternativ']]
    for gammal, ny in par:
        traff = [d for d in ut if gammal in d.get('kommentar', '')]
        assert len(traff) == 1, (g['id'], gammal)
        traff[0]['kommentar'] = traff[0]['kommentar'].replace(gammal, ny)
    return ut


def u_2_769(g):
    a = [li(r'Andragradsregression i GeoGebra: <code>RegPoly</code>',
            p(r'Skriv trycken i kolumn A och livslängderna i kolumn B i GeoGebras kalkylblad. Markera dem, högerklicka och '
              r'välj <strong>Skapa</strong> och <strong>Lista med punkter</strong>. Skriv sedan '
              r'<code>RegPoly(lista1, 2)</code>.'), mt(r'y\approx-9{,}37x^2+4633x-443\,200'))]
    b = [li(r'Största värdet i GeoGebra: <code>Extrempunkt</code>',
            p(r'Om regressionskurvan heter \(f\) ger <code>Extrempunkt(f)</code> toppen vid \(x\approx247\). Det stämmer '
              r'med tabellen, där livslängden är störst vid 241 kPa.')),
         li(r'Kontroll med symmetrilinjen \(x=-\frac{p}{2}\)',
            p(r'Bryt ut \(-9{,}37\).'), mt(r'y\approx-9{,}37\,(x^2-494{,}4x+47\,300)'), p(r'Då är \(p=-494{,}4\).'),
            mt(r'x=-\frac{-494{,}4}{2}'), mt(r'x\approx247'))]
    ut = delf(g, (a, r'\(y\approx-9{,}37x^2+4633x-443\,200\).'), (b, 'Cirka 247 kPa.'))
    ut['ledtrad'] = p('Gör en andragradsregression i GeoGebra. Största värdet för en andragradsfunktion finns på '
                      'symmetrilinjen.')
    ut['geogebra'] = True
    return ut


def u_2_770(g):
    return enkel(
        [li(r'Kvoten är nästan densamma: cirka \(1{,}6\)',
            p('Ökningen blir större för varje steg, och värdena multipliceras med nästan samma tal varje gång. Det är '
              'kännetecknet för en exponentialmodell.'))],
        'En exponentiell modell.',
        alternativ=alt(g, ('ökar med ungefär samma faktor', 'ökar med nästan samma faktor')))


def u_2_771(g):
    return enkel(
        [li(r'Lika stor minskning varje timme: cirka \(7{,}5\) liter',
            p('Punkterna ligger nästan på en rät linje som lutar nedåt. Bränslet minskar lika mycket varje timme, så en '
              'linjär modell med negativ lutning passar.'))],
        'En linjär modell med negativ lutning.',
        t=byt_t(g, ('Punkter som minskar ungefär lika mycket', 'Punkter som minskar nästan lika mycket')),
        alternativ=alt(g, ('Ungefär lika stor minskning', 'Nästan lika stor minskning')))


def u_2_772(g):
    return enkel(
        [li(r'Punkterna har en topp',
            p('Höjden ökar, når ett största värde och minskar igen.')),
         li(r'Bara en andragradsfunktion \(y=ax^2+bx+c\) vänder',
            p('En linjär modell och en exponentialmodell är antingen växande eller avtagande hela tiden.'))],
        'En andragradsmodell.')


def u_2_773(g):
    s = g['s']
    byt = [
        ('<p class="facit-rubrik">Avrunda k och m till en decimal</p>',
         r'<p class="facit-rubrik">\(k\) och \(m\) med en decimal</p>'),
        (r'\[k\approx3{,}97\approx4{,}0\qquad m\approx52{,}01\approx52{,}0\]',
         r'\[k\approx3{,}97\approx4{,}0\]</div><div class="facit-matte">\[m\approx52{,}01\approx52{,}0\]'),
        ('Valpen växer med ungefär 4,0 cm per vecka', 'Valpen växer med cirka 4,0 cm per vecka'),
    ]
    for a, b in byt:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    assert 'qquad' not in s and 'ungefär' not in s
    return dict(s=s)


def u_2_774(g):
    return enkel(
        [li(r'Exponentiell regression ger \(y=a\cdot b^x\)',
            p('Skriv timmarna i kolumn A och antalen i kolumn B i GeoGebras kalkylblad. Markera dem, välj '
              '<strong>Tvåvariabels regressionsanalys</strong> och sedan <strong>Exponentiell</strong>.'),
            mt(r'y\approx3{,}00\cdot1{,}40^x')),
         li(r'Förändringsfaktorn \(b\approx1{,}40\)',
            p(r'Antalet ökar med cirka 40 % per timme. Kontroll: \(\frac{4{,}2}{3{,}0}=1{,}4\).'))],
        r'\(b\approx1{,}40\).')


def u_2_775(g):
    return enkel(
        [li(r'Exponentiell regression: \(y\approx3{,}00\cdot1{,}40^x\)',
            p('Skriv tabellen i GeoGebras kalkylblad, välj <strong>Tvåvariabels regressionsanalys</strong> och '
              '<strong>Exponentiell</strong>.')),
         li(r'Sätt in \(x=8\)', mt(r'y(8)=3{,}00\cdot1{,}40^8'), mt(r'\approx44{,}6'),
            p('Prognosen gäller bara om tillväxten fortsätter på samma sätt tre timmar efter mätperioden.'))],
        'Cirka 45 tusen bakterier.')


def u_2_776(g):
    return enkel(
        [li(r'\(R^2\) nära \(1\): modellen följer punkterna väl',
            p(r'Den exponentiella modellen har högst \(R^2\), 0,995. Andragradsmodellen har 0,97 och den linjära 0,88.')),
         li('Se också på punkterna',
            p('Ett högt värde räcker inte ensamt. Man bör se att kurvan följer punkterna och att modelltypen är rimlig i '
              'sammanhanget.'))],
        'Den exponentiella modellen.',
        alternativ=alt(g, ('Den har högst R², alltså närmast 1.', 'Den har högst R², det vill säga närmast 1.')))


def u_2_777(g):
    return enkel(
        [li(r'Modellen bygger på data för \(2\le t\le10\) år',
            p('40 år ligger långt utanför de åldrar där det finns mätningar.')),
         li(r'\(L(40)=315\) cm är orimligt',
            p('Barn växer inte i samma takt hela livet. Tillväxten avstannar i tonåren, så modellen kan inte användas '
              'långt utanför mätområdet.'))],
        'Modellen gäller inte långt utanför åldrarna 2–10 år, så värdet är orimligt.',
        alternativ=alt(g, ('Extrapolation långt utanför mätområdet ger fel.',
                           'Att använda modellen långt utanför mätområdet ger fel.')))


def u_2_900(g):
    return enkel(
        [li(r'Lika stor minskning varje timme: cirka \(2\) liter',
            p('Punkterna ligger nästan på en rät linje som lutar nedåt. Vattnet minskar lika mycket varje timme, så en '
              'linjär modell passar.'))],
        'En linjär modell.')


def u_2_901(g):
    return enkel(
        [li(r'Samma faktor varje timme: cirka \(1{,}5\)',
            p('Ökningen blir större för varje timme, men antalet multipliceras med nästan samma tal. Det är typiskt för '
              'exponentiell tillväxt.'))],
        'En exponentiell modell.')


def u_2_902(g):
    return enkel(
        [li(r'Punkterna bildar en båge: en parabel \(y=ax^2+bx+c\)',
            p(r'Höjden ökar först och minskar sedan. En andragradsfunktion med negativt \(a\) har den formen. En linje '
              'eller en exponentialfunktion vänder aldrig.'))],
        'En andragradsmodell.')


def u_2_904(g):
    return enkel(
        [li(r'Förändringsfaktorn \(0{,}85\): 85 % finns kvar varje år', mt(r'1-0{,}85=0{,}15'), mt(r'0{,}15=15\,\%'))],
        '15 %.')


def u_2_905(g):
    return enkel(
        [li(r'\(R^2\) ligger mellan \(0\) och \(1\)',
            p('Ett värde nära 1 betyder att modellen följer mätpunkterna mycket väl. Det säger inte hur många punkter som '
              'ligger exakt på kurvan, och inget om hur snabbt modellen ökar.'))],
        'Modellen följer mätpunkterna mycket väl.')


def u_2_907(g):
    return enkel(
        [li(r'Antalet fördubblas varje vecka: kvoten är \(2\)', mt(r'\frac{100}{50}=\frac{200}{100}=2'),
            mt(r'\frac{400}{200}=\frac{800}{400}=2'),
            p('Ökningarna 50, 100, 200 och 400 är inte lika stora. Samma faktor varje steg ger en exponentiell modell.'))],
        'En exponentiell modell.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
