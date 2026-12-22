r"""Ma4 4.223–4.238 hade samma fyra delfrågor i sexton uppgifter (fas 5, omgång 12, 2026-12-22).

4.223–4.226 är kvar som grundträning. De andra tolv har samma tal z₁ och z₂ (utom 4.228) men tre olika uppsättningar frågor:
kombinationer, konjugat och multiplikation. Svar och facit räknas ut här.

  python -X utf8 tools/ma4-komplexa-variation-2026-12-22.py [--skriv] [annan målfil]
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
steg = D.steg

KOMB = ('4.227', '4.230', '4.233', '4.236')
KONJ = ('4.228', '4.231', '4.234', '4.237')
MULT = ('4.229', '4.232', '4.235', '4.238')


def summa(*termer):
    """(tal, suffix)-par som ett uttryck: [(3,''),(-2,'i')] ger 3-2i."""
    ut = ''
    for v, suf in termer:
        if v == 0:
            continue
        b = '' if abs(v) == 1 and suf else str(abs(v))
        ut += ('-' if v < 0 else '+' if ut else '') + b + suf
    return ut or '0'


def f(z):
    return summa((int(z.real), ''), (int(z.imag), 'i'))


def par(z):
    return f'({f(z)})'


def svar(z):
    return str(int(z.real)) if z.imag == 0 else f'{int(z.real)}{int(z.imag):+d}*i'


def utveckla(u, v):
    """Produkten u·v: ledet med i² och ledet där i² = −1 är insatt."""
    a, b, c, d = (int(x) for x in (u.real, u.imag, v.real, v.imag))
    return summa((a * c, ''), (a * d, 'i'), (b * c, 'i'), (b * d, 'i^2')), summa((a * c, ''), (a * d + b * c, 'i'), (-b * d, ''))


VAR = 'realdelar och imaginärdelar var för sig'
I2 = r'Använd \(i^2=-1\)'


def produkt(u, v):
    ett, tva = utveckla(u, v)
    return [steg('Multiplicera ihop parenteserna', f'{par(u)}{par(v)}={ett}'), steg(I2, f'{tva}={f(u * v)}')]


def kombinationer(x, y):
    a, b = int(x.real), int(x.imag)
    kv = f'{a}^2{"+" if b > 0 else "-"}2\\cdot{a}\\cdot {summa((abs(b), "i"))}+{"(" + summa((abs(b), "i")) + ")^2" if abs(b) > 1 else "i^2"}'
    regel = r'Första kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)' if b > 0 else r'Andra kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)'
    return [
        ('Bestäm \\(2z_1+z_2\\).', [steg(f'Multiplicera in 2 och addera {VAR}', f'2{par(x)}+{par(y)}={par(2 * x)}+{par(y)}={f(2 * x + y)}')], 2 * x + y,
         'I vilken ordning räknar du? Vilka delar hör sedan ihop?'),
        ('Bestäm \\(z_1-3z_2\\).', [steg(f'Multiplicera in 3 och subtrahera {VAR}', f'{par(x)}-3{par(y)}={par(x)}-{par(3 * y)}={f(x - 3 * y)}')], x - 3 * y,
         'Vad blir det andra talet efter multiplikationen? Vad gör minustecknet med båda delarna?'),
        ('Bestäm \\(z_1^2\\).', [steg(regel, f'{par(x)}^2={kv}'), steg(I2, f'{summa((a * a, ""), (2 * a * b, "i"), (-b * b, ""))}={f(x * x)}')], x * x,
         'Vilken regel gäller för kvadraten på en parentes? Vad är \\(i^2\\)?'),
        ('Bestäm \\(\\overline{z_2}\\).', [steg('Konjugatet: byt tecken på imaginärdelen', f'\\overline{{z_2}}=\\overline{{{f(y)}}}={f(y.conjugate())}')], y.conjugate(),
         'Vilken del av talet byter tecken i konjugatet?')]


def konjugat(x, y):
    xk, yk = x.conjugate(), y.conjugate()
    a, b = abs(int(x.real)), abs(int(x.imag))
    return [
        ('Bestäm \\(\\overline{z_1}+z_2\\).', [steg('Konjugatet: byt tecken på imaginärdelen', f'\\overline{{z_1}}={f(xk)}'),
                                              steg(f'Addera {VAR}', f'{par(xk)}+{par(y)}={f(xk + y)}')], xk + y,
         'Vad blir konjugatet till \\(z_1\\)? Vilka delar hör sedan ihop?'),
        ('Bestäm \\(z_1-\\overline{z_2}\\).', [steg('Konjugatet: byt tecken på imaginärdelen', f'\\overline{{z_2}}={f(yk)}'),
                                              steg(f'Subtrahera {VAR}', f'{par(x)}-{par(yk)}={f(x - yk)}')], x - yk,
         'Vad blir konjugatet till \\(z_2\\)? Vad gör minustecknet med båda delarna?'),
        ('Bestäm \\(z_1\\overline{z_1}\\).', [steg('Ett tal gånger sitt konjugat: \\((a+bi)(a-bi)=a^2+b^2\\)', f'{par(x)}{par(xk)}={a}^2+{b}^2={f(x * xk)}')], x * xk,
         'Vad händer med termerna som innehåller \\(i\\) när ett tal multipliceras med sitt konjugat?'),
        ('Bestäm \\(\\overline{z_1+z_2}\\).', [steg(f'Addera först {VAR}', f'z_1+z_2={par(x)}+{par(y)}={f(x + y)}'),
                                              steg('Konjugatet: byt tecken på imaginärdelen', f'\\overline{{{f(x + y)}}}={f((x + y).conjugate())}')], (x + y).conjugate(),
         'Vad ska räknas ut först, summan eller konjugatet?')]


def multiplikation(x, y):
    yk = y.conjugate()
    a, b = int(x.real), int(x.imag)
    p = x * y
    return [
        ('Bestäm \\(z_2-z_1\\).', [steg(f'Subtrahera {VAR}', f'{par(y)}-{par(x)}={f(y - x)}')], y - x,
         'Vilket tal står först? Vad gör minustecknet med båda delarna i det andra?'),
        ('Bestäm \\(iz_1\\).', [steg(f'Multiplicera in \\(i\\) och använd \\(i^2=-1\\)', f'i{par(x)}={summa((a, "i"), (b, "i^2"))}={f(1j * x)}')], 1j * x,
         'Vad blir \\(i\\) gånger realdelen, och vad blir \\(i\\) gånger imaginärdelen?'),
        ('Bestäm \\(z_1\\overline{z_2}\\).', [steg('Konjugatet: byt tecken på imaginärdelen', f'\\overline{{z_2}}={f(yk)}')] + produkt(x, yk), x * yk,
         'Vad blir konjugatet till \\(z_2\\)? Hur många produkter blir det när parenteserna multipliceras?'),
        ('Bestäm imaginärdelen av \\(z_1z_2\\).', produkt(x, y) + [steg('Imaginärdelen: talet framför \\(i\\)', f'\\operatorname{{Im}}(z_1z_2)={int(p.imag)}')], complex(p.imag),
         'Vad blir produkten på formen \\(a+bi\\)? Vilket av talen \\(a\\) och \\(b\\) är imaginärdelen?')]


KORTLED = {KOMB: 'Vad räknar du ut först: produkten eller summan? Vad är \\(i^2\\)?', KONJ: 'Vilken del byter tecken i ett konjugat? I vilken ordning räknar du?',
           MULT: 'Vad är \\(i^2\\)? Vilka termer hör ihop efter multiplikationen?'}


def komplext(s):
    return complex(re.sub(r'(?<![\d])i', '1i', s).replace('i', 'j'))


def main():
    k = D.Kortbyte('mato2')
    for grupp, gor, niva in ((KOMB, kombinationer, 1), (KONJ, konjugat, 2), (MULT, multiplikation, 2)):
        for uid in grupp:
            q = k.kopia(uid)
            if uid == '4.228':  # med 2+2i blev både b och d reella
                q['spelIntro'] = q['spelIntro'].replace('z_2=2+2i', 'z_2=2+3i')
            x, y = (komplext(s) for s in re.search(r'z_1=(.*?)\\\) och \\\(z_2=(.*?)\\\)', q['spelIntro']).groups())
            delar = gor(x, y)
            assert [d['etikett'] for d in q['spelDelar']] == list('abcd')
            q['t'] = q['spelIntro'] + '<p>' + D.RAD.join(f'{e}) {d[0]}' for e, d in zip('abcd', delar)) + '</p>'
            text = [(st, f'\\({f(v)}\\)') for _, st, v, _l in delar]
            q['s'] = '<div class="facit-v2 facit-stegvis">' + ''.join(
                f'<div class="facit-del"><span class="facit-mark">{e})</span><div class="facit-arbete">{D.kropp(*x_)}</div></div>' for e, x_ in zip('abcd', text)) + '</div>'
            q['rättSvar'] = [svar(v) for _, _s, v, _l in delar]
            q['ledtrad'], q['traningsniva'] = f'<p>{KORTLED[grupp]}</p>', niva
            for d, (fr, _s, _v, led), t in zip(q['spelDelar'], delar, text):
                d['fraga'], d['s'], d['ledtrad'], d['traningsniva'] = f'<p>{fr}</p>', D.facit(*t), f'<p>{led}</p>', niva
            k.byt(q)
    mal = [a for a in sys.argv[1:] if a != '--skriv']
    if mal:
        k.fil = mal[0]
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
