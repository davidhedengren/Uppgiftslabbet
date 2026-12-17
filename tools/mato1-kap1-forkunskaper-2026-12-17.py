"""Ma3c kapitel 1: inget som eleverna inte har gått igenom än (2026-12-17).

Följer användarens beslut 2026-12-17 om gränsvärde: inga vänster- och högergränsvärden förrän vid deriverbarhet
(kapitel 3), och talet e först i området talet_e (kapitel 2). Samma sak gäller derivata, som införs i kapitel 2, och
naturliga logaritmer. Kapitel 1 läses före allt det.

- kontinuitet: 23 lösningar, ledtrådar och alternativ använde \\lim_{x\\to a^\\pm} eller orden vänster- och
  högergränsvärde. Nu står det att båda uttrycken ska ge samma värde i skarven, som i läroboken.
- tangent_sekant, gransvarde, polynomekvationer och polynomfunktioner: 12 kort använde derivata eller
  deriveringsregler. Lutningen bestäms nu med en sekant som krymper, dubbelroten i 3.33 med faktorisering, och
  extrempunkterna i 1.246 med grafen.
- funktioner: 1.430 och 1.434 får 0,6^t och 0,97^t i stället för e (samma modeller som 1.431 och 1.435 i gransvarde),
  och 1.273 löses med lg (Ma2) i stället för ln.

Svaren är oförändrade.

  python -X utf8 tools/mato1-kap1-forkunskaper-2026-12-17.py [--skriv]
"""
import json
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

LIMS = r'\(\lim\limits_{x\to a^-}f(x)=\lim\limits_{x\to a^+}f(x)\)'
SKARV = 'Gränsvärdet finns när ' + LIMS

B = {
    # ---------- kontinuitet ----------
    '1.121': [('ledtrad', r'<p>Kontinuitet i en punkt betyder att vänstergränsvärde, högergränsvärde och funktionsvärde ska mötas i samma värde. För en styckvis funktion räcker det därför inte att bara sätta in punkten i ena uttrycket.</p>',
               r'<p>Eftersom \(f\) är kontinuerlig för \(x=2\) närmar sig \(f(x)\) värdet \(f(2)\). Vad närmar sig då summan?</p>')],
    '1.124': [('s', r'<li><p>För en punkt inne i definitionsmängden betyder det att vänstergränsvärdet och högergränsvärdet båda är lika med \(f(a)\).</p></li>', '')],
    '1.133': [('s', r'<p>Gränsvärdet från vänster är</p>', r'<p>Uttrycket \(x^2+1\) ger när \(x=2\)</p>'),
              ('s', r'<p>Högerdelen och funktionsvärdet ger \(2a-1\).</p>', r'<p>Uttrycket \(ax-1\), som också ger \(f(2)\), blir \(2a-1\).</p>')],
    '1.157': [('ledtrad', r'<p>Kontinuitet i en punkt betyder att vänstergränsvärde, högergränsvärde och funktionsvärde ska mötas i samma värde. För en styckvis funktion räcker det därför inte att bara sätta in punkten i ena uttrycket.</p>',
               r'<p>Förkorta kvoten för \(x\ne3\). Vilket värde närmar sig den när \(x\) går mot 3? Det värdet måste \(f(3)\) ha.</p>')],
    '1.278': [('s', r'<li><p>Vänstervärdet är \(f(2)=2^2-3=1\).</p></li><li><p>För kontinuitet måste högergränsvärdet också vara 1: \(2a+5=1\), alltså \(a=-2\).</p></li>',
               r'<li><p class="facit-rubrik">Uttrycket för \(x\le2\) ger funktionsvärdet</p><div class="facit-matte">\[f(2)=2^2-3=1\]</div></li><li><p class="facit-rubrik">Uttrycket \(ax+5\) ska också ge 1 när \(x=2\)</p><div class="facit-matte">\[2a+5=1\quad\Rightarrow\quad a=-2\]</div></li>')],
    '1.484': [('s', r'<li><p class="facit-rubrik">Vänstergränsvärdet</p><div class="facit-matte">\[\lim_{x\to1^-}(x+2)=3\]</div></li><li><p class="facit-rubrik">Högergränsvärdet och funktionsvärdet</p><div class="facit-matte">\[\lim_{x\to1^+}3=3,\qquad f(1)=3\]</div></li><li><p class="facit-rubrik">Alla tre är 3</p>',
               r'<li><p class="facit-rubrik">Uttrycket \(x+2\) när \(x\) närmar sig 1</p><div class="facit-matte">\[1+2=3\]</div></li><li><p class="facit-rubrik">Den andra delen och funktionsvärdet</p><div class="facit-matte">\[f(1)=3\]</div></li><li><p class="facit-rubrik">Båda delarna ger 3</p>'),
              ('s', r'Ja; vänstergränsvärdet, högergränsvärdet och \(f(1)\) är alla 3.', r'Ja; \(x+2\) närmar sig 3, och \(f(1)=3\).'),
              ('ledtrad', r'när \(x\) går mot 1 från vänster?', r'när \(x\) går mot 1?')],
    '1.821': [('s', r'<li><p class="facit-rubrik">Grafen hoppar</p><div class="facit-matte">\[\lim_{x\to1^-}f(x)=2\ne3=f(1)\]</div></li>',
               r'<li><p class="facit-rubrik">Grafen hoppar</p><p>Grafen närmar sig höjden 2, men funktionsvärdet är 3. Grafen hänger inte ihop i \(x=1\).</p></li>')],
    '1.928': [('s', r'<li><p class="facit-rubrik">Gränsvärdena från vänster och höger</p><div class="facit-matte">\[\lim_{x\to1^-}f(x)=2,\qquad \lim_{x\to1^+}f(x)=4\]</div></li>',
               r'<li><p class="facit-rubrik">Grafen närmar sig två olika höjder vid \(x=1\)</p><p>När \(x\) närmar sig 1 närmar sig grafen 2 på den ena sidan och 4 på den andra.</p></li>')],
    '1.1436': [('s', r'I skarven ska delarna ge samma värde: \(\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=f(a)\)', r'I skarven \(x=2\) ska delarna ge samma värde')],
    '1.1440': [('s', r'<p class="facit-rubrik">Den vänstra delen närmar sig \(3^2\)</p><div class="facit-matte">\[\lim_{x\to3^-}x^2=9\]</div>',
                r'<p class="facit-rubrik">Uttrycket \(x^2\) närmar sig \(3^2\)</p><div class="facit-matte">\[3^2=9\]</div>')],
    '1.1594': [('s', r'Avgiften gör ett hopp, så den är inte kontinuerlig där: \(\lim\limits_{t\to1^-}A(t)\ne\lim\limits_{t\to1^+}A(t)\)', r'Avgiften gör ett hopp vid \(t=1\), så den är inte kontinuerlig där')],
    '1.1595': [('s', SKARV + r'</p><p>Från vänster: \(\lim\limits_{x\to2^-}(x+9)=11\). Från höger är \(f(x)=b\).</p>',
                r'I skarven \(x=2\) ska båda uttrycken ge samma värde</p><p>Uttrycket \(x+9\) ger \(2+9=11\). Det andra uttrycket är \(b\).</p>')],
    '1.1601': [('s', r'Kostnaden är inte kontinuerlig: \(\lim\limits_{x\to a^-}K\ne\lim\limits_{x\to a^+}K\) vid gränsen', r'Kostnaden gör ett hopp vid \(x=10\)')],
    '1.1603': [('s', SKARV + r'</p><p>Från höger: \(\lim\limits_{x\to1^+}(2x+6)=8\). Från vänster är \(f(x)=k\).</p>',
                r'I skarven \(x=1\) ska båda uttrycken ge samma värde</p><p>Uttrycket \(2x+6\) ger \(2\cdot1+6=8\). Det andra uttrycket är \(k\).</p>')],
    '1.1605': [('s', SKARV + r'</p><div class="facit-matte">\[\begin{aligned}&\lim_{x\to-1^-}(ax-2)=-a-2\\&\lim_{x\to-1^+}(x^2+6)=1+6=7\end{aligned}\]',
                r'I skarven \(x=-1\) ska båda uttrycken ge samma värde</p><div class="facit-matte">\[\begin{aligned}&a\cdot(-1)-2=-a-2\\&(-1)^2+6=7\end{aligned}\]')],
    '1.1606': [('s', SKARV, r'Vid \(x=100\) ska båda uttrycken ge samma kostnad')],
    '1.1609': [('s', r'Inget hopp: \(\lim\limits_{t\to5^-}T(t)=\lim\limits_{t\to5^+}T(t)\)', r'Inget hopp: båda uttrycken ger samma temperatur när \(t=5\)')],
    '1.1612': [('s', SKARV + r'</p><div class="facit-matte">\[\begin{aligned}&\lim_{x\to3^-}kx^2=9k\\&\lim_{x\to3^+}(x+k)=3+k\end{aligned}\]',
                r'I skarven \(x=3\) ska båda uttrycken ge samma värde</p><div class="facit-matte">\[\begin{aligned}&k\cdot3^2=9k\\&3+k\end{aligned}\]')],
    '1.1613': [('s', r'Jämför \(\lim\limits_{x\to2^-}f(x)\) och \(\lim\limits_{x\to2^+}f(x)\)</p><div class="facit-matte">\[\begin{aligned}&\lim_{x\to2^-}(x^2+1)=5\\&\lim_{x\to2^+}(2x+14)=18\end{aligned}\]',
                r'Sätt in \(x=2\) i båda uttrycken</p><div class="facit-matte">\[\begin{aligned}&2^2+1=5\\&2\cdot2+14=18\end{aligned}\]')],
    '1.1615': [('s', SKARV + r' vid \(x=-1\)', r'I skarven \(x=-1\) ska de två uttrycken ge samma värde'),
               ('s', SKARV + r' vid \(x=2\)', r'I skarven \(x=2\) ska de två uttrycken ge samma värde')],
    '1.1616': [('s', r'Kontinuerlig vid \(t=3\): \(\lim\limits_{t\to3^-}s(t)=\lim\limits_{t\to3^+}s(t)\)', r'Kontinuerlig vid \(t=3\): båda uttrycken ger samma sträcka')],
    '1.1620': [('s', SKARV + r' vid \(x=1\)', r'I skarven \(x=1\) ska båda uttrycken ge samma värde')],
    '1.1621': [('s', SKARV + r' vid \(x=c\)</p><div class="facit-matte">\[\begin{aligned}&\lim_{x\to c^-}x^2=c^2\\&\lim_{x\to c^+}(5x-6)=5c-6\end{aligned}\]</div>',
                r'I skarven \(x=c\) ska båda uttrycken ge samma värde</p><p>När \(x=c\) ger uttrycken \(c^2\) och \(5c-6\).</p>')],
    # ---------- derivata före kapitel 2 ----------
    '1.226': [('s', r"När \(h\to0\) blir den tangentens lutning, alltså \(f'(1)\).",r'När \(h\to0\) närmar sig den tangentens lutning i \(x=1\).')],
    '1.246': [('s', r'<li><p>Derivatan är \(p_a^{\prime}(x)=3x^2-3\), så extrempunkterna ligger vid \(x=\pm1\).</p></li>',
               r'<li><p>Grafen till \(y=x^3-3x\) har sina extrempunkter vid \(x=-1\) och \(x=1\). Det syns när man ritar grafen, och glidaren flyttar bara grafen uppåt eller nedåt.</p></li>')],
    '3.33': [('s', r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list"><li><p>En dubbelrot vid \(x=1\) kräver både \(p(1)=0\) och \(p^{\prime}(1)=0\).</p></li><li><p>\(p(1)=a-1\), så \(a=1\).</p></li><li><p>Då är \(p^{\prime}(x)=3x^2+2x-5\) och \(p^{\prime}(1)=0\).</p></li><li><p>Alltså är \(x=1\) en dubbelrot.</p></li></ol></div>',
              r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list"><li><p class="facit-rubrik">\(x=1\) är ett nollställe: \(p(1)=0\)</p><div class="facit-matte">\[1+a-5+3=0\quad\Rightarrow\quad a=1\]</div></li><li><p class="facit-rubrik">Faktorisera \(p(x)=x^3+x^2-5x+3\)</p><p>Eftersom \(p(1)=0\) är \(x-1\) en faktor. Polynomdivision ger</p><div class="facit-matte">\[p(x)=(x-1)(x^2+2x-3)=(x-1)(x-1)(x+3)\]</div></li><li><p class="facit-rubrik">Faktorn \(x-1\) finns två gånger</p><div class="facit-matte">\[p(x)=(x-1)^2(x+3)\]</div><p>Därför är \(x=1\) en dubbelrot.</p></li></ol><p class="facit-svar"><strong>Svar:</strong> \(a=1\)</p></div>'),
             ('ledtrad', r'<p>Vid en dubbelrot gäller både \(p(x)=0\) och \(p^{\prime}(x)=0\) i samma punkt.</p>',
              r'<p>Sätt in \(x=1\) för att bestämma \(a\). Faktorisera sedan polynomet och se hur många gånger faktorn \(x-1\) finns.</p>')],
    '1.171': [('ledtrad', r"<p>Kandidater fås där \(f'(x)=0\) eller derivatan saknas. Kontrollera teckenbytet hos \(f'\) (eller använd andraderivatan) för att avgöra om punkten verkligen är max, min eller terrass.</p>",
               r'<p>Minimipunkten syns direkt i uttrycket \((x-2)^2-1\). Jämför sedan med funktionsvärdena i intervallets ändpunkter.</p>')],
    '1.261': [('s', r'<li><p>När \(h\) blir liten närmar sig sekanten tangenten vid \(x=1\).</p></li><li><p>Lutningen närmar sig \(f^{\prime}(1)\).</p></li><li><p>\(f^{\prime}(x)=3x^2-2\), alltså \(f^{\prime}(1)=1\).</p></li><li><p>Sekantens lutning närmar sig därför \(\boxed{1}\).</p></li></ol></div><p class="facit-svar"><strong>Svar: \(1\)</strong></p>',
               r'<li><p class="facit-rubrik">Funktionsvärdena i \(A\) och \(B\)</p><div class="facit-matte">\[\begin{aligned}f(1)&=1-2+1=0\\f(1+h)&=(1+h)^3-2(1+h)+1=h+3h^2+h^3\end{aligned}\]</div></li><li><p class="facit-rubrik">Sekantens lutning: \(k=\dfrac{f(1+h)-f(1)}{h}\)</p><div class="facit-matte">\[k=\frac{h+3h^2+h^3}{h}=1+3h+h^2\]</div></li><li><p class="facit-rubrik">Låt \(h\) gå mot 0</p><div class="facit-matte">\[\lim_{h\to0}(1+3h+h^2)=1\]</div><p>Sekanten närmar sig tangenten i \(A\), som har lutningen 1.</p></li></ol></div><p class="facit-svar"><strong>Svar:</strong> Sekantens lutning är \(1+3h+h^2\). Den närmar sig 1.</p>'),
              ('ledtrad', r'<p>När \(h\) blir liten närmar sig sekanten tangenten vid \(x=1\). Lutningen närmar sig \(f^{\prime}(1)\).</p>',
               r'<p>Beräkna \(f(1+h)-f(1)\) och dividera med \(h\). Vad händer med uttrycket när \(h\) går mot 0?</p>')],
    '1.827': [('s', r'<p>Derivatan i P är tangentens lutning, alltså 2.</p>', '')],
    '1.865': [('s', r"""<li><p class="facit-rubrik">Kurvans lutning i P: derivatan \(f'(x)=\dfrac{3x^2}{4}\)</p><div class="facit-matte">\[f'(0)=\frac{3\cdot0^2}{4}=0\]</div></li>""",
               r'<li><p class="facit-rubrik">Kurvans lutning i P: en sekant genom \((0,\,0)\) och \((h,\,h^3/4)\)</p><div class="facit-matte">\[k=\frac{h^3/4-0}{h-0}=\frac{h^2}{4}\to0\quad\text{när }h\to0\]</div></li>'),
              ('ledtrad', r'<p>Jämför linjens lutning med derivatans värde i P.</p>',
               r'<p>Jämför linjens lutning med kurvans lutning i P. Hur lutar en sekant genom P när den andra punkten närmar sig P?</p>')],
    '1.866': [('t', r'Bestäm \(f^{\prime}(2)\).', 'Hur stor är kurvans lutning i P?'),
              ('s', 'Derivatan i en punkt är tangentens lutning', 'Kurvans lutning i P är tangentens lutning'),
              ('s', r"k=0{,}8=f'(2)", r'k=0{,}8'),
              ('s', r"<strong>Svar:</strong> \(f'(2)=0{,}8\)", r'<strong>Svar:</strong> Lutningen är 0,8.')],
    '1.981': [('s', r"""<li><p class="facit-rubrik">Tangentens lutning är derivatan</p><div class="facit-matte">\[f'(x)=2x=5\quad\Rightarrow\quad x=2{,}5\]</div></li>""",
               r'<li><p class="facit-rubrik">Tangentens lutning i \(x=a\): låt en sekant krympa</p><div class="facit-matte">\[\frac{(a+h)^2-a^2}{h}=\frac{2ah+h^2}{h}=2a+h\ \to\ 2a\]</div></li><li><p class="facit-rubrik">Samma lutning som sekanten: \(2a=5\)</p><div class="facit-matte">\[a=2{,}5\]</div></li>')],
    '1.984': [('s', r"\[f'(a)=\lim_{h\to0}", r'\[k=\lim_{h\to0}')],
    '1.982': [('s', r"""<li><p class="facit-rubrik">Kontrollera med derivatan</p><div class="facit-matte">\[f'(x)=x\quad\Rightarrow\quad f'(3)=3\]</div></li>""", '')],
    # ---------- e och ln före kapitel 2 ----------
    '1.430': [('t', r'2e^{-0{,}5t}', r'2\cdot0{,}6^{t}'),
              ('s', 'Då är exponentialfaktorn e⁰ = 1.', r'Då är \(0{,}6^0=1\).')],
    '1.434': [('t', r'3{,}4e^{-0{,}03t}', r'3{,}4\cdot0{,}97^{t}'),
              ('s', r'Sätt in \(t=0\): \(e^0=1\)', r'Sätt in \(t=0\): \(0{,}97^0=1\)'),
              ('s', r'3{,}4\cdot e^{0}', r'3{,}4\cdot0{,}97^{0}')],
    '1.273': [('s', r'<ol class="facit-steglista" role="list"><li><p>Sätt \(N(t)=5000\) och dividera med 1200: \[1{,}18^t=\frac{5000}{1200}.\]</p></li><li><p>Logaritmera båda leden och använd \(\ln(a^t)=t\ln a\): \[t=\frac{\ln(5000/1200)}{\ln(1{,}18)}\approx8{,}62.\]</p></li><li><p>Modellen når alltså 5000 bakterier efter cirka <strong>8,62 timmar</strong>.</p></li></ol>',
               r'<ol class="facit-steglista" role="list"><li><p class="facit-rubrik">Sätt \(N(t)=5000\) och dividera med 1200</p><div class="facit-matte">\[1{,}18^t=\frac{5000}{1200}\]</div></li><li><p class="facit-rubrik">Logaritmera båda leden: \(\lg a^t=t\cdot\lg a\)</p><div class="facit-matte">\[t=\frac{\lg(5000/1200)}{\lg1{,}18}\approx8{,}62\]</div></li></ol><p class="facit-svar"><strong>Svar:</strong> Efter cirka 8,6 timmar.</p>')],
}
ALT_1484 = [
    {'txt': r'Nej; \(x+2\) närmar sig 2 medan \(f(1)=3\).', 'ratt': False, 'kommentar': r'När \(x\) går mot 1 närmar sig \(x+2\) värdet \(1+2=3\), inte 2.'},
    {'txt': r'Ja; \(x+2\) närmar sig 3, och \(f(1)=3\).', 'ratt': True},
    None,  # tredje alternativet är oförändrat
    {'txt': r'Nej; de två delarna ger olika värden vid \(x=1\), även om \(f(1)=3\).', 'ratt': False, 'kommentar': r'Båda delarna ger 3: \(1+2=3\) och 3.'},
]
FORBJUDET = re.compile(r"\\to\s*-?[\d.,{}a-c]+\^\{?[-+]|vänstergränsvärde|högergränsvärde|f'\(|\\prime|[Dd]erivat|(?<![a-zA-Z\\])e\^|e⁰|\\ln")


def main():
    k = Kortbyte('mato1')
    for uid, par in B.items():
        q = k.kopia(uid)
        assert q['omr'] in ('kontinuitet', 'gransvarde', 'tangent_sekant', 'polynomekvationer', 'polynomfunktioner', 'funktioner'), uid
        for f, a, b in par:
            if a not in q[f] and (b == '' or b in q[f]):
                continue  # redan gjort
            assert q[f].count(a) == 1, (uid, f, a[:60], q[f].count(a))
            q[f] = q[f].replace(a, b)
        if uid == '1.484':
            gamla = q['alternativ']
            assert len(gamla) == 4 and gamla[1]['ratt']
            q['alternativ'] = [n if n is not None else gamla[i] for i, n in enumerate(ALT_1484)]
        assert not FORBJUDET.search(json.dumps([q['t'], q['s'], q['ledtrad'], q.get('alternativ')], ensure_ascii=False)), uid
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
