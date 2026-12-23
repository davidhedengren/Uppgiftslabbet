# Omgång 55: tio facit i Matf1 och Ma4 där steg saknade rubrik eller bara gav resultatet.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte


def m(*rader):
    return ''.join(rf'<div class="facit-matte">\[{r}\]</div>' for r in rader)


def p(t):
    return f'<p>{t}</p>'


def st(rubrik, *kropp):
    return f'<li><p class="facit-rubrik">{rubrik}</p>{"".join(kropp)}</li>'


def arbete(svar, *steg):
    return f'<ol class="facit-steglista" role="list">{"".join(steg)}</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p>'


OMSLAG = '<div class="facit-v2 facit-stegvis">'
MINST = r'Binomialfördelning: \(P(X=k)=\binom nk p^k(1-p)^{n-k}\)'
POLAR = [
    st(r'Absolutbelopp: \(|a+bi|=\sqrt{a^2+b^2}\)', m(r'|z|=\sqrt{1^2+\left(\sqrt3\right)^2}=2')),
    st(r'Argumentet: \(\tan v=\dfrac ba\)', m(r'\tan v=\sqrt3\ \Rightarrow\ v=\frac{\pi}{3}'), p(r'Talet ligger i första kvadranten, så \(z=2e^{i\pi/3}\).')),
]

# (kurs, id): {del: arbete}
DELAR = {
    ('matf1', '1.36'): {'b': arbete('Koefficienten är 4032.',
        st(r'\(y^8\) kräver fyra faktorer \(y^2\)', p(r'De fem andra parenteserna bidrar med \(2x\). De fyra platserna kan väljas på \(\binom94=126\) sätt.')),
        st(r'Potensen \((2x)^5\) ger faktorn \(2^5\)', m(r'\binom94\cdot2^5=126\cdot32=4032')))},
    ('matf1', '1.664'): {
        'b': arbete('24 sätt', st('Ordna de fyra andra', p('Adam sitter redan i mitten. De fyra andra kan sätta sig på de fyra platser som är kvar.'), m(r'4!=4\cdot3\cdot2\cdot1=24'))),
        'c': arbete('48 sätt', st('Välj vem som sitter först', p('Det finns 2 val: Adam eller Bertil.')),
                    st('Ordna de fyra andra och multiplicera', m(r'4!=24', r'2\cdot24=48')))},
    ('matf1', '1.717'): {
        'a': arbete(r'\(\dfrac{16384}{78125}\approx0{,}210\)', st('Oberoende händelser: multiplicera sannolikheterna', p('Alla sju pilar ska träffa mitten.'), m(r'0{,}8^7=\frac{16384}{78125}\approx0{,}210'))),
        'c': arbete(r'\(\dfrac{13312}{15625}\approx0{,}852\)',
                    st(MINST, p('Minst fem träffar betyder 5, 6 eller 7 träffar.'),
                       m(r'\begin{aligned}&P(5)=\binom75\cdot0{,}8^5\cdot0{,}2^2\approx0{,}2753\\&P(6)=\binom76\cdot0{,}8^6\cdot0{,}2\approx0{,}3670\\&P(7)=0{,}8^7\approx0{,}2097\end{aligned}')),
                    st('Addera sannolikheterna', m(r'0{,}2753+0{,}3670+0{,}2097=0{,}8520')))},
    ('matf1', '2.682'): {
        'c': arbete('1', st(r'Byt \(a\) och \(b\) mot resterna', m(r'3a+b^2\equiv3\cdot2+3^2=15\pmod 7')), st('Räkna ut resten av 15', m(r'15=2\cdot7+1\ \Rightarrow\ 15\equiv1\pmod 7'))),
        'd': arbete('2', st(r'Hitta en potens av 2 som har resten 1', m(r'2^3=8\equiv1\pmod 7')),
                    st(r'Dela upp exponenten: \(10=3\cdot3+1\)', m(r'2^{10}=\left(2^3\right)^3\cdot2\equiv1^3\cdot2=2\pmod 7')))},
    ('matf1', '4.525'): {
        'b': arbete('500 individer per tidsenhet', st('Tillväxten är störst vid halva bärförmågan', p(r'\(y^{\prime}\) är ett andragradsuttryck i \(y\) med nollställena 0 och 200. Det är störst mitt emellan, vid \(y=100\).'), m(r'y^{\prime}=10\cdot100\cdot(1-0{,}5)=500'))),
        'c': arbete(r'\(y\approx5{,}1\) och \(y\approx194{,}9\)',
                    st(r'Sätt \(y^{\prime}=50\)', m(r'10y-0{,}05y^2=50', r'y^2-200y+1\,000=0')),
                    st(r'pq-formeln: \(y=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)', m(r'y=100\pm\sqrt{100^2-1\,000}=100\pm\sqrt{9\,000}', r'y\approx5{,}1\quad\text{eller}\quad y\approx194{,}9')))},
    ('mato2', '4.107'): {
        'a': arbete(r'\(z^5=16-16\sqrt3\,i\).', *POLAR,
                    st(r'De Moivres formel: \(\left(re^{iv}\right)^n=r^ne^{inv}\)', m(r'z^5=2^5e^{i5\pi/3}=32e^{i5\pi/3}')),
                    st(r'Gå tillbaka till formen \(a+bi\)', m(r'\begin{aligned}&32\left(\cos\frac{5\pi}{3}+i\sin\frac{5\pi}{3}\right)\\&=32\left(\frac12-\frac{\sqrt3}{2}i\right)=16-16\sqrt3\,i\end{aligned}'))),
        'b': arbete(r'\(\dfrac1z=\dfrac14-\dfrac{\sqrt3}{4}i=\dfrac12e^{-i\pi/3}\).',
                    st(r'Förläng med nämnarens konjugat \(1-i\sqrt3\)', m(r'\frac1z=\frac{1-i\sqrt3}{(1+i\sqrt3)(1-i\sqrt3)}=\frac{1-i\sqrt3}{4}', r'\frac1z=\frac14-\frac{\sqrt3}{4}i')),
                    st(r'Polär form: \(z=2e^{i\pi/3}\)', p(r'\(|z|=\sqrt{1+3}=2\) och argumentet är \(\frac{\pi}{3}\).'), m(r'\frac1z=\frac{1}{2e^{i\pi/3}}=\frac12e^{-i\pi/3}'))),
        'c': arbete(r'\(\left|\dfrac{1}{z}\right|=\dfrac12\), och \(|z|\,\left|\dfrac{1}{z}\right|=2\cdot\frac12=1\).',
                    st(r'Absolutbelopp: \(|a+bi|=\sqrt{a^2+b^2}\)', m(r'|z|=\sqrt{1^2+\left(\sqrt3\right)^2}=\sqrt4=2')),
                    st(r'Förläng med konjugatet \(1-i\sqrt3\)', m(r'\frac1z=\frac{1-i\sqrt3}{4}=\frac14-\frac{\sqrt3}{4}i', r'\left|\frac1z\right|=\sqrt{\frac{1}{16}+\frac{3}{16}}=\sqrt{\frac14}=\frac12')),
                    st('Kontroll', m(r'|z|\cdot\left|\frac1z\right|=2\cdot\frac12=1')))},
}
# (kurs, id, steg utan rubrik, rubrik)
RUBRIK = [
    ('matf1', '4.613', r'\[y(3)=12\cdot2=24\]', 'Multiplicera det sista värdet med 2'),
    ('mato2', '2.662', r'\[\sin 270^\circ=-1\]', r'Kontrollera med enhetscirkeln: \(\sin v\) är \(y\)-koordinaten'),
    ('mato2', '2.695', r'\[\tan45^\circ=1\]', r'Punktens \(y\)-koordinat är \(\tan45^\circ\)'),
    ('mato2', '2.701', r'\[0+c=1{,}5\ \Rightarrow\ c=1{,}5\]', r'Sätt in punkten \((0^\circ,\,1{,}5)\)'),
]


def main(skriv):
    K = {k: Kortbyte(k) for k in ('matf1', 'mato2')}
    for (kurs, uid), nya in DELAR.items():
        q = K[kurs].kopia(uid)
        if not q['s'].startswith(OMSLAG + '<div class="facit-del">'):   # 4.107 hade ett gemensamt steg före a)
            q['s'] = re.sub(r'^(<div class="facit-v2[^>]*>)<ol.*?</ol>(?=<div class="facit-del">)', r'\1', q['s'], flags=re.S)
        for namn, a in nya.items():
            d = next(d for d in q['spelDelar'] if str(d['etikett']).strip(')') == namn)
            d['s'] = OMSLAG + a + '</div>'
            bitar = q['s'].split('<div class="facit-del">')
            i = next(i for i, b in enumerate(bitar) if b.startswith(f'<span class="facit-mark">{namn})</span>'))
            sist = '</div>' if i == len(bitar) - 1 else ''
            bitar[i] = f'<span class="facit-mark">{namn})</span><div class="facit-arbete">{OMSLAG}{a}</div></div></div>{sist}'
            q['s'] = '<div class="facit-del">'.join(bitar)
        K[kurs].byt(q)
    for kurs, uid, matte, rubrik in RUBRIK:
        q = K[kurs].kopia(uid)
        ny = f'<li><p class="facit-rubrik">{rubrik}</p><div class="facit-matte">{matte}</div></li>'
        q['s'] = q['s'].replace(f'<li><div class="facit-matte">{matte}</div></li>', ny)
        assert ny in q['s'], uid
        K[kurs].byt(q)
    # 4.534: uträkningen till a) stod ovanför märket
    q = K['matf1'].kopia('4.534')
    tom = '<ol class="facit-steglista" role="list"></ol>'
    if tom in q['s']:
        ol = re.match(re.escape(OMSLAG) + r'(<ol.*?</ol>)', q['s'], re.S)[1]
        q['s'] = q['s'].replace(ol, '', 1).replace(tom, ol)
        K['matf1'].byt(q)
    for k in K.values():
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
