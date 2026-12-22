r"""Fler Fy2-uppgifter får ett verkligt sammanhang, och fem figurer rättas (fas 5, omgång 11, 2026-12-22).

Tal och svar är oförändrade. I 4.302 går ljuset nu nerifrån vattnet upp i luften, som i texten. Vinkeletiketterna i 4.301,
4.302 och 4.306 låg på strålarna. 2.87 och 2.193 hade texten ”Luftens förskjutning” utan någon ritad våg.

  python -X utf8 tools/fy2-sammanhang-2026-12-22.py [--skriv] [annan målfil]
"""
import importlib.util
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location('dubbletter22', os.path.join(HÄR, 'dubbletter-2026-12-22.py'))
D = importlib.util.module_from_spec(sp)
sp.loader.exec_module(D)

NYA = {
    '2.46': ['En elev skakar ena änden av ett långt rep. Vågen i repet får frekvensen 6,0 Hz och våglängden 1,5 m. Bestäm vågens utbredningshastighet.'],
    '2.47': ['En våg rör sig längs en tvättlina med hastigheten 12 m/s och har frekvensen 4,0 Hz. Bestäm våglängden.'],
    '2.73': ['En flöjt kan ses som ett rör som är öppet i båda ändar. Röret är 0,68 m långt. Bestäm grundtonens frekvens.'],
    '2.74': ['En pipa i en panflöjt är sluten i ena änden och öppen i den andra. Pipan är 0,40 m lång. Bestäm grundtonens frekvens.'],
    '2.87': ['En elev blåser över öppningen på ett plaströr som är slutet i andra änden. Röret är 42,5 cm långt och ljudhastigheten är 340 m/s. Bestäm grundtonens frekvens.'],
    '2.189': ['En sträng med längden 1,2 m är fast i båda ändar. Våghastigheten är 36 m/s.', 'Bestäm frekvensen för den fjärde harmoniska tonen.'],
    '2.193': ['En orgelpipa är sluten i ena änden och öppen i den andra. Pipan är 0,85 m lång och ljudhastigheten är 340 m/s.', 'Bestäm grundtonens frekvens.'],
    '4.301': ['En laserstråle i luft träffar vattenytan i ett akvarium. Infallsvinkeln är 40°.', 'Bestäm brytningsvinkeln.'],
    '4.302': [r'En lampa i en damm lyser snett upp mot vattenytan. Vattnet har brytningsindex 1,33 och infallsvinkeln i vattnet är 30°.', 'Bestäm brytningsvinkeln i luften.'],
    '4.304': ['En elev lyser med en laser på ett genomskinligt block. Infallsvinkeln är 45° och brytningsvinkeln i blocket är 28°.', 'Bestäm blockets brytningsindex.'],
    '4.306': [r'En glasskiva ligger på en vattenyta. En ljusstråle går genom glaset och ned i vattnet. Glaset har \(n=1{,}50\) och vattnet har \(n=1{,}33\). Infallsvinkeln i glaset är 35°.',
              'Bestäm brytningsvinkeln i vattnet.'],
    '4.347': ['Ett tunt glasögonglas är gjort av plast med brytningsindex 1,70. Ljus går från plasten till luft.', 'Bestäm gränsvinkeln för totalreflektion.'],
    '4.348': ['En dykare lyser snett upp mot vattenytan. Vattnet har brytningsindex 1,33.', 'Bestäm gränsvinkeln för totalreflektion.'],
    '4.458': ['En het ugnsplåt har arean 0,60 m², temperaturen 240 °C och emissionstalet 0,74. Bestäm den effekt som plåten strålar ut.'],
    '4.476': ['En smed hettar upp ett järnstycke till 850 °C. Vid vilken våglängd är strålningen från järnet störst?'],
    '4.75': ['En blå lysdiod sänder ut fotoner med energin 2,6 eV.', 'Bestäm ljusets våglängd i nm.'],
    '4.340': [r'En röd lysdiod sänder ut fotoner med energin \(1{,}80\,\mathrm{eV}\).', 'Bestäm ljusets våglängd i nm.'],
}
LED = {'4.458': 'Vilken temperatur har plåten i kelvin? Vad betyder emissionstalet?',
       '4.476': 'Vilken temperatur har järnet i kelvin? Hur hör den ihop med våglängden där strålningen är störst?'}
SVAR = {'4.304': ('Materialets brytningsindex är 1,51.', 'Blockets brytningsindex är 1,51.')}


def tal(h):
    return sorted(re.findall(r'\d+(?:,\d+)?', re.sub(r'<svg.*?</svg>', '', h, flags=re.S).replace('{,}', ',').replace('4:e', '')))


def main():
    k = D.Kortbyte('fy2')
    for uid, stycken in NYA.items():
        q = k.kopia(uid)
        m = re.search(r'(?:<(?:span|div)[^>]*>)?<svg.*', q['t'], re.S)
        fig = m[0] if m else ''
        assert not re.search(r'<p\b[^>]*>[^<]', fig), uid
        ny = ''.join(f'<p>{s}</p>' for s in stycken)
        assert tal(ny) == tal(q['t']), (uid, tal(ny), tal(q['t']))
        assert not q.get('spelDelar') and ('<svg' in fig) == ('<svg' in q['t']), uid
        if uid in ('2.87', '2.193'):
            fig, n = re.subn(r'<text [^>]*>Luftens förskjutning</text>', '', fig)
            assert n == 1, uid
        if uid == '4.301':
            fig = D.flytta(D.flytta(fig, '40°', 217, 76), 'β = ?', 264, 232)
        if uid == '4.306':
            fig = D.flytta(D.flytta(fig, '35°', 219, 75), 'β = ?', 268, 213)
        if uid == '4.302':
            fig = D.flytta(D.flytta(D.upp_och_ner(fig), '30°', 222, 205), 'β = ?', 268, 67)
            fig = D.flytta(D.flytta(D.flytta(fig, 'n₁ = 1,33', 77, 242), 'n₂ = 1', 77, 45), 'normal', 205, 26)
        q['t'] = ny + fig
        if uid in LED:
            q['ledtrad'] = f'<p>{LED[uid]}</p>'
        if uid in SVAR:
            assert q['s'].count(SVAR[uid][0]) == 1
            q['s'] = q['s'].replace(*SVAR[uid])
        k.byt(q)
    mal = [a for a in sys.argv[1:] if a != '--skriv']
    if mal:
        k.fil = mal[0]
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
