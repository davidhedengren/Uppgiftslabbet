"""Omgång 30: formler i löpande text skrivs som matematik även i Fy1 och Fy2 (samma regler som i
formler-i-text-2026-12-22.py). Svarsraderna ändras inte, eftersom Kunskapsgymmets rättning läser dem.

Dessutom: ångbildningsvärmet heter l med rakt index å, Ma1 skriver dm med riktig exponent i formler och
P(röd) får raka bokstäver.

    python -X utf8 tools/formler-i-text-fysik-2026-12-22.py [--skriv] [--visa]
"""
import importlib.util, os, re, sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
spec = importlib.util.spec_from_file_location('formler', os.path.join(HÄR, 'formler-i-text-2026-12-22.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

bas = F.giltig


def giltig(u, fore, efter):
    if not bas(u, fore, efter):
        return False
    if re.search(r'[⁰¹²³⁴⁵⁶⁷⁸⁹)][ \u00a0]$', fore) and re.match(r'[a-zA-ZΩ][ \u00a0]?[=≈]', u):
        return False   # "10⁻⁶ s = 1,00 µs" är en enhet
    if re.match(r'[A-Z][ \u00a0][+−]', u) or re.match(r'[−-][A-Z]$', u) or re.match(r'[ \u00a0]?[⊥∥ℓ₀-₉]', efter):
        return False
    if re.search(r'[⊥∥ℓ₀-₉]$', fore) or re.match(r'N·', u):
        return False
    if re.search(r'·\s?\d+(?:,\d+)?$', u) and re.match(r'[ \u00a0]?[a-zA-ZΩ]*[ \u00a0]?[=≈]', efter):
        return False   # hela räkningar i text lämnas som de är
    return True


F.giltig = giltig
SVAR = re.compile(r'(<p class="facit-svar">[\s\S]*?</p>)')


# v₀ = 11, m₁ = 1,0, M = 4,0 · 10²⁴ och μ = 0,22: samma skrivsätt som v = 11 i samma mening
SUB = str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')
SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')
STORHET = re.compile(r'(?<![\wåäöÅÄÖ·/+−=(-])(?<![·/+−=][ \u00a0])([A-Za-zμµα-ω])([₀-₉]?)[ \u00a0]?([=≈])[ \u00a0]?([−-]?)(\d+(?:,\d+)?)'
                     r'(?:[ \u00a0]?·[ \u00a0]?10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?(?![\d,]*\d|[ \u00a0]\d{3}|[ \u00a0]?[·/+−=^°%(²³]|[a-zåäö])')
GREK = {'μ': '\\mu', 'µ': '\\mu', 'α': '\\alpha', 'β': '\\beta', 'γ': '\\gamma', 'θ': '\\theta', 'λ': '\\lambda',
        'η': '\\eta', 'ρ': '\\rho', 'ω': '\\omega', 'φ': '\\varphi'}


def storhet(m):
    bok, sub, rel, minus, tal, pot = m.groups()
    fore = m.string[:m.start()]
    if not (sub or pot or bok in GREK) or re.search(r'[⁰¹²³⁴⁵⁶⁷⁸⁹\d][ \u00a0]$', fore) or 'α' <= bok <= 'ω' and bok not in GREK:
        return m.group(0)
    u = GREK.get(bok, bok) + ('_' + sub.translate(SUB) if sub else '')
    u += '=' if rel == '=' else '\\approx'
    u += ('-' if minus else '') + tal.replace(',', '{,}')
    if pot:
        u += '\\cdot10^{' + pot.translate(SUP) + '}'
    F.bytta.append(('index', m.group(0), '\\(' + u + '\\)', m.string[max(0, m.start() - 22):m.end() + 18]))
    return '\\(' + u + '\\)'


def falt(txt, uid, extra=frozenset()):
    ut = []
    for i, d in enumerate(SVAR.split(txt)):
        if i % 2 == 0:
            bitar = F.SKYDD.split(d)
            bitar[::2] = [STORHET.sub(storhet, x) for x in bitar[::2]]
            d = F.segment(''.join(bitar), '\\(' in txt or bool(extra), uid, extra)
        ut.append(d)
    return ''.join(ut)


def rak(txt):
    txt = re.sub(r'l_(?:å|\{å\})', lambda m: 'l_{\\text{å}}', txt)
    txt = re.sub(r'R₂ = R₃ = (\d+)(?:,(\d))?(?=[ \u00a0]Ω)', lambda m: '\\(R_2=R_3=' + m.group(1) + ('{,}' + m.group(2) if m.group(2) else '') + '\\)', txt)
    return txt.replace('F_Ö', 'F_{\\text{Ö}}')


def main():
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = k.kopia(uid)
            if q.get('historisk'):
                continue
            alt = bool(q.get('alternativ'))
            for o in [q] + (q.get('spelDelar') or []):
                for f in ('t', 'spelIntro', 'fraga', 's', 'ledtrad'):
                    if not o.get(f):
                        continue
                    if kurs == 'ma1':
                        o[f] = re.sub(r'\\text\{( ?)([cdkm]?m)([²³])\}', lambda m: '\\text{' + m.group(1) + m.group(2) + '}^' + {'²': '2', '³': '3'}[m.group(3)], o[f])
                        o[f] = o[f].replace('P(röd)', 'P(\\text{röd})') if '\\(P(röd)' in o[f] else o[f]
                        continue
                    if not (alt and f in ('t', 's')):
                        o[f] = falt(o[f], kurs + ':' + uid + ' ' + f)
                    o[f] = rak(o[f])
            if kurs != 'ma1' and not alt:   # delen får samma bokstäver som matematik som hela uppgiften
                for hel, del_ in (('s', 's'), ('t', 'spelIntro'), ('t', 'fraga'), ('t', 't')):
                    bok = F.bokstaver(q.get(hel) or '')
                    for o in (q.get('spelDelar') or []) + ([q] if del_ == 'spelIntro' else []):
                        if o.get(del_) and bok:
                            o[del_] = falt(o[del_], kurs + ':' + uid + ' ' + del_, bok)
            k.byt(q)
        print(kurs, end=': ')
        k.spara(skriv)


if __name__ == '__main__':
    main()
    if '--visa' in sys.argv:
        for b in F.bytta:
            print(b[0], '|', b[1], '|', b[2], '|', b[3])
