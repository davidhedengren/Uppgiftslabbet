r"""Kvalitetslyftet omgång 304: Kunskapsgymmet visar en deluppgift i taget. I 31 delar i matematiken började facit med ett
tal eller en derivata från en tidigare del utan att visa var värdet kom ifrån. Nu finns uträkningen med.

    python -X utf8 tools/delens-facit-star-sjalvt-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

M = '<div class="facit-matte">'
B = '</div>' + M


def text(rad, mening):
    """Lägg en mening före det formelblock som börjar med rad."""
    return (M + rad, f'<p>{mening}</p>' + M + rad)


def fore(rad, *nya):
    """Lägg formelblock före det block som börjar med rad."""
    return (M + rad, M + B.join([*nya, rad]))


RADER = {
    'mato1': {
        '2.792': [text(r'\[31{,}5e^{-0{,}7t}=0{,}96e^{0{,}08t}', r"Derivatan är \(S'(t)=-31{,}5e^{-0{,}7t}+0{,}96e^{0{,}08t}\).")],
        '2.795': [text(r'\[\Delta t\approx\frac{50}{540e^{-0{,}45}}', r"Derivatan är \(M'(t)=-540e^{-0{,}45t}\), så massan minskar med \(540e^{-0{,}45}\) g/h när \(t=1\).")],
        '2.784': [('Förändringsfaktorn 1,1163 per vecka</p>' + M, r'Förändringsfaktorn per vecka är \(e^{0{,}11}\)</p>' + M + r'\[e^{0{,}11}\approx1{,}1163\]' + B)],
        '2.786': [fore(r'\[e^k=0{,}65^{1/4}', r'\[e^{4k}=\frac{3900}{6000}=0{,}65\]')],
        '2.793': [(r'<p>Medlemsantalen är lika när \(e^{0{,}06t}=1{,}5\), alltså när</p>' + M,
                   '<p>Sätt medlemsantalen lika:</p>' + M + r'\[1200e^{0{,}03t}=800e^{0{,}09t}\]' + B + r'\[e^{0{,}06t}=1{,}5\]' + B),
                  (r"\[A'\approx44{,}1,\qquad B'\approx132{,}3\]", r"\[A'\approx0{,}03\cdot1470=44{,}1\]" + B + r"\[B'\approx0{,}09\cdot1470=132{,}3\]")],
        '2.797': [(r"<li><p class=\"facit-rubrik\">Derivatan: \(T'(t)=-60k\,e^{-kt}\)".replace('\\"', '"'),
                   r'<li><p class="facit-rubrik">Jämför hur mycket temperaturen sjunker</p><p>Den sjunker 30 °C under de första fyra minuterna och 15 °C under de nästa fyra. '
                   r'Sänkningen halveras alltså på fyra minuter.</p>' + M + r'\[e^{-4k}=\frac12\quad\Rightarrow\quad k=\frac{\ln2}{4}\approx0{,}1733\]' + B
                   + r'\[A-\frac A2=30\quad\Rightarrow\quad A=60\]</div></li>' + r"""<li><p class="facit-rubrik">Derivatan: \(T'(t)=-60k\,e^{-kt}\)""")],
        '2.80': [fore(r"\[f'(0)=\frac15\cdot1", r"\[f'(x)=2\cdot\frac1{10}e^{x/10}=\frac15e^{x/10}\]")],
        '1.1022': [(r'&p(2)=27\\&p(-1)=6', r'&p(2)=32+8-14+1=27\\&p(-1)=-4+2+7+1=6')],
        '2.20': [fore(r"\[f(0)=3e^0=3,\qquad", r"\[f'(x)=3\cdot0{,}5e^{0{,}5x}=1{,}5e^{0{,}5x}\]")],
    },
    'mato2': {
        '4.331': [('<p>Räkna med fler decimaler än de som visas.</p>', '<p>De reella nollställena är cirka −1,968, 0,817 och 1,890. Räkna med fler decimaler än de som visas.</p>')],
        '1.58': [(r'<p>Formlerna för dubbla vinkeln ger \(\sin2x=\dfrac{120}{169}\) och \(\cos2x=\dfrac{119}{169}\).</p>',
                  '<p>Använd formlerna för dubbla vinkeln:</p>' + M + r'\[\sin2x=2\cdot\frac{5}{13}\cdot\frac{12}{13}=\frac{120}{169}\]' + B
                  + r'\[\cos2x=\frac{144}{169}-\frac{25}{169}=\frac{119}{169}\]</div>')],
        '1.130': [(r'och \(\dfrac{12}{13}\) och addera</p>' + M,
                   r'och \(\dfrac{12}{13}\) och addera</p><p>I en rätvinklig triangel med motstående katet 5 och hypotenusa 13 är den andra kateten '
                   r'\(\sqrt{13^2-5^2}=12\). Därför är \(\cos v=\dfrac{12}{13}\).</p>' + M)],
        '2.172': [fore(r"\[f'(1)=3\cdot(-3)^2", r"\[f'(x)=3(x^2-4x)^2\cdot(2x-4)\]")],
        '2.71': [fore(r"\[f'(3)=\frac{1}{3-2}", r"\[f'(x)=\frac{1}{x-2}\]")],
        '2.72': [fore(r"\[T'(4)=1{,}3", r"\[T'(x)=5\cos(0{,}26x)\cdot0{,}26=1{,}3\cos(0{,}26x)\]")],
        '2.76': [fore(r"\[f'(3)=2\cdot3-4=2\]", r"\[f'(x)=2x-4\]")],
    },
    'matf1': {
        '4.568': [('Starthastigheten är 49 m/s, vilket ger lösningen', r'Högerledet är 0 när \(v=-245{,}5\). Starthastigheten är 49 m/s, vilket ger lösningen')],
    },
    'ma1': {
        '1.1827': [text(r'\[\frac{48}{1{,}25}', r'Resan tar \(\dfrac{24}{48}+\dfrac{24}{32}=1{,}25\) h.')],
        '6.130': [('Denna månad får övrig konsumtion vara högst 23', 'Denna månad är sparkravet 0,20 · 23 500 = 4 700 kr. Övrig konsumtion får vara högst 23')],
        '2.188': [(r'nära gränsen</p>' + M + r'\[M(4)\approx25', r'nära gränsen</p><p>Mängden efter \(t\) timmar är \(M(t)=80\cdot0{,}75^t\) mg.</p>' + M + r'\[M(4)=80\cdot0{,}75^4\approx25'),
                  (r'\[M(5)\approx19{,}0\lt', r'\[M(5)=80\cdot0{,}75^5\approx19{,}0\lt')],
        '3.221': [('Ränta på medelskulden i tolv månader</p>' + M,
                   'Ränta på medelskulden i tolv månader</p><p>Skulden minskar lika mycket varje månad, från 120\u00a0000 kr till 10\u00a0000 kr.</p>' + M
                   + r'\[\frac{120\,000+10\,000}{2}=65\,000\]' + B)],
        '3.127': [fore(r'\[162\,000-120\,000', r'\[10\cdot12\cdot1\,350=162\,000\]'),
                  ('Hur mycket större är 162 000 än lånet?', 'Hur många betalningar blir det på 10 år? Hur mycket större är summan än lånet?')],
        '7.26': [('multiplicera med 62,5</p>' + M, r'multiplicera med 62,5</p><p>En centimeter på utskriften är \(\dfrac{1}{0{,}80}=1{,}25\) cm på originalet och '
                  r'\(1{,}25\cdot50=62{,}5\) cm i verkligheten.</p>' + M)],
        '5.136': [(r'=1-0{,}729\\&=0{,}271', r'=1-0{,}90^3\\&=1-0{,}729=0{,}271')],
        '6.86': [fore(r'\[P(5)=500\cdot1{,}1^5\]', r'\[a^2=\frac{605}{500}=1{,}21\]', r'\[a=1{,}1\]'),
                 ('facit-rubrik">Sätt in \\(t=5\\)', 'facit-rubrik">Bestäm förändringsfaktorn \\(a\\) och sätt in \\(t=5\\)')],
        '7.11': [('multiplicera med 40\u00a0000</p>' + M, 'multiplicera med 40\u00a0000</p><p>Vägen på 1,6 km är 160\u00a0000 cm lång. En centimeter på kartan är alltså '
                  r'\(\dfrac{160\,000}{4{,}0}=40\,000\) cm i verkligheten.</p>' + M)],
        '3.88': [fore(r'\[8\,908{,}27-8\,200', r'\[8\,200\cdot1{,}028^3\approx8\,908{,}27\]')],
        '3.62': [('110 % av förra årets antal</p>' + M, r'110 % av förra årets antal</p><p>Två år i rad ger \(q^2=\dfrac{121}{100}=1{,}21\), så \(q=1{,}1\).</p>' + M)],
    },
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            if ersatt(q, par):
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
