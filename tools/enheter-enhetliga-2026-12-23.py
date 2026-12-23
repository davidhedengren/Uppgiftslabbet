# Omgång 60: samma enhet skrivs på samma sätt i hela banken.
# liter och ml (inte L och mL), Ns och Nm (inte N·s och N·m), ⁻¹ och ³ (inte ^-1 och ^3), mikrotecknet µ före enheter.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'rättSvar')
BIT = re.compile(r'(<svg.*?</svg>|<img\b[^>]*>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)
# enheten i formler: \mathrm{L}, \text{ L/min}, men inte index som R_{\mathrm{L}}
MATTE = re.compile(r'(?<!_)(?<!_\{)(?<!\^\{)\\(mathrm|text)\{([^{}]*)\}')
STOR = re.compile(r'(?<![A-Za-zåäöÅÄÖ_\\])([mdcµμ]?)L(?![A-Za-zåäöÅÄÖ_])')
TAL = r'(?<=[0-9])((?:\s|\u00a0|&nbsp;)*)'
MIKRO = re.compile(r'μ(?=(?:[smFCJNgVTWlHA]|Wb|Bq|Sv|Gy)(?![A-Za-zåäö]))')
SVAR = {'N·s': 'Ns', 'N·m': 'Nm', 'min^-1': 'min⁻¹', 'år^-1': 'år⁻¹', 'km^-1': 'km⁻¹', 'm^3': 'm³',
        'L': 'liter', 'mL': 'ml', 'L/min': 'liter/min', 'L/s': 'liter/s'}
IMPULS = {('fy1', i) for i in ('5.601', '5.602', '5.604', '5.606')} | {('fy2', '3.44')}


# kort där beteckningen eller enheten avvek från resten av banken
SMATT = {
    ('fy1', '8.454'): [(r'\(E=mL\)', r'\(E=l_s m\)')],
    ('fy1', '8.462'): [(r'\(Q=mc\Delta T\)', r'\(E=cm\Delta T\)'), (r'\(Q_{\mathrm{smälta}}=mL\)', r'\(E=l_s m\)'),
                       (r'Q_{\mathrm{', r'E_{\mathrm{'), (r'\[Q=27', r'\[E=27')],
    ('fy1', '4.540'): [('lika med 0,70mg.', r'lika med \(0{,}70mg\).')],
    ('fy1', '4.448'): [('Normalkraften är inte mg<', r'Normalkraften är inte \(mg\)<'), ('μmg', r'\(\mu mg\)')],
    ('matf1', '3.297'): [('cirka 0,093 mm/s, alltså 93 µm/s', 'cirka 0,093 mm/s'), ('cirka 0,057 mm/s, alltså 57 µm/s', 'cirka 0,057 mm/s'),
                         (r'\approx0{,}0093\ \mathrm{cm/s}', r'\approx0{,}0093\ \mathrm{cm/s}=0{,}093\ \mathrm{mm/s}'),
                         (r'\approx0{,}0057\ \mathrm{cm/s}', r'\approx0{,}0057\ \mathrm{cm/s}=0{,}057\ \mathrm{mm/s}')],
}


def byt_smatt(s, par):
    for a, b in par:
        if a not in b or b not in s:
            s = s.replace(a, b)
    return s


def liter(p, kort):
    return p + 'l' if p or kort else 'liter'


def text(s, kort):
    # utanför formler: tal + L, mL, och sammansatta enheter som kg/L och L/min
    s = re.sub(TAL + r'([mdcµμ]?)L(?![A-Za-zåäö_=0-9])', lambda m: (m[1] or ' ') + liter(m[2], kort), s)
    s = re.sub(r'\b(kg|MJ|mg|g|kr|kWh|kPa)/([md]?)L\b', r'\1/\2l', s)
    s = re.sub(r'(?<![A-Za-z])L/(min|s|h)\b', ('l/' if kort else 'liter/') + r'\1', s)
    return re.sub(r'\bmL\b', 'ml', s)


def matte(s):
    return MATTE.sub(lambda m: '\\%s{%s}' % (m[1], STOR.sub(lambda x: liter(x[1], m[2][:x.start()].endswith('/')), m[2])), s)


def falt(s):
    ut = []
    fore = ''
    for b in BIT.split(s):
        if b.startswith('<img'):  # inbäddade bilder rörs inte
            pass
        elif b.startswith('<svg'):
            b = re.sub(r'(?<=>)[^<]+', lambda m: MIKRO.sub('µ', text(m[0], True)), b)
            b = re.sub(r'(aria-label=")([^"]*)', lambda m: m[1] + MIKRO.sub('µ', text(m[2], False)), b)
        elif b.startswith(('\\(', '\\[')):
            b = matte(b)
        else:
            if fore.endswith('\\)'):
                b = re.sub(r'^((?:\s|\u00a0)+)L(?=[\s.,/)])', r'\1liter', b)
            b = re.sub(r'(?<=ml till )L\b', 'liter', MIKRO.sub('µ', text(b, False)))
        fore = b
        ut.append(b)
    s = ''.join(ut)
    return re.sub(r'(\\mu\\mathrm\{)L\}|(\\mu\s*\\mathrm\{)liter\}', lambda m: (m[1] or m[2]) + 'l}', s)


def enhet(e):
    if isinstance(e, list):
        return [enhet(x) for x in e]
    return MIKRO.sub('µ', SVAR.get(e, e)) if e else e


def ga(o, f):
    for k in FALT:
        if isinstance(o.get(k), str):
            o[k] = f(o[k])
    if o.get('svarEnhet'):
        o['svarEnhet'] = enhet(o['svarEnhet'])
    for lista in ('spelDelar', 'alternativ'):
        for d in o.get(lista) or []:
            ga(d, f)


def main(skriv, visa):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        n = 0
        for uid, q0 in list(k.Q.items()):
            q = k.kopia(uid)
            ga(q, falt)
            if (kurs, uid) in IMPULS:
                ga(q, lambda s: s.replace('N·s', 'Ns').replace('N·m', 'Nm').replace('N\\cdot s', 'Ns').replace('N\\cdot m', 'Nm'))
            if (kurs, uid) == ('fy1', '2.36'):
                ga(q, lambda s: s.replace('\\(5{,}8\\ \\mathrm l\\)', '5,8 liter'))
            if (kurs, uid) in SMATT:
                ga(q, lambda s: byt_smatt(s, SMATT[kurs, uid]))
            if (kurs, uid) == ('matf1', '3.297'):  # räknas i cm, svaret i mm
                q['svarEnhet'], q['rättSvar'], q['tolerans'] = ['mm/s', 'mm/s'], [0.0926, 0.0574], [0.0006, 0.0006]
            if q != q0:
                n += 1
                k.byt(q)
                if visa:
                    import difflib, json
                    a, b = json.dumps(q0, ensure_ascii=False), json.dumps(q, ensure_ascii=False)
                    ut = []
                    for m in re.finditer(r'(?:liter|\bml|µ\w|\bl(?:/\w+)?|Ns|Nm|⁻¹|m³)', b):
                        bit = b[max(0, m.start() - 14):m.end() + 8]
                        if bit not in a and bit not in ut:
                            ut.append(bit)
                    print(kurs, uid, ' ¦ '.join(ut[:6]))
        print(kurs, n)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--visa' in sys.argv)
