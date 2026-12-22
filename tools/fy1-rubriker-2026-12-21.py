r"""Fy1: rubriker med formler i facit som bara hade löptext (kvalitetslyftet fas 5, 2026-12-21).

Texten står i tools/fy1-rubriker-<område>-2026-12-21.txt, skriven för hand kort för kort:

  ## 5.32            kortet
  ? / ?a             ny ledtråd för hela kortet / för del a
  d a c              delkorten hör till del a och c (utan raden: alla delar i ordning)
  a)                 del a (kort utan delar saknar raden)
  ihop               uppgiften har inga bokstäver men flera delkort. a), b) … är delkorten, och arbetsbladet
                     får alla steg i följd med ett enda svar (= före a, annars det gamla)
  # rubrik           nytt steg enligt agent/FACITMALL.md
  $ formel           facit-matte. 0,45 blir 0{,}45, 30 000 blir 30\,000 och ~kg·m/s en enhet
  text               stycke, [F] är facits gamla figur, <table… en färdig tabell
  = svar             nytt svar, utan raden behålls det gamla. =d gäller bara delkortet

  python -X utf8 tools/fy1-rubriker-2026-12-21.py [område …] [--skriv] [--visa id …]
"""
import glob
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte, objektspann  # noqa: E402

# Värden och fält som inte är text: {id: [(gammalt, nytt)]}, som JSON i kortets objekt.
VARDEN = {
    # Delkortet ger −2,84 kg·m/s. Den som räknar vidare med det oavrundade värdet från a ska också få rätt.
    '5.381': [('"svarVardesiffror": [', '"svarTabell": {\n      "1": [\n        -51.54545454545455\n      ]\n    },\n    "svarVardesiffror": [')],
    # Samma sak med tiden 0,0833 s.
    '5.397': [('"svarVardesiffror": [', '"svarTabell": {\n      "2": [\n        22336.5\n      ]\n    },\n    "svarVardesiffror": [')],
    # Antalet verk beräknas ur mätvärden med två värdesiffror. Då ska även 2 660 och 2 700 godtas.
    '5.591': [('"numeriskt",\n      "heltal"', '"numeriskt",\n      "numeriskt"'), ('"svarVardesiffror": [\n      3,\n      null', '"svarVardesiffror": [\n      3,\n      3')],
}


def tex(t):
    def enhet(m):
        e = m.group(1).replace('·', r'\cdot ')
        return r'\ \mathrm{' + e + '}'
    t = t.replace('\u00b5', '\u03bc')  # KaTeX kan inte mikrotecknet, bara grekiskt my
    t = t.replace('~°C', r'\ ^\circ\mathrm C').replace('~J/(kg·K)', r'\ \mathrm{J/(kg\cdot K)}').replace('~kJ/(kg·K)', r'\ \mathrm{kJ/(kg\cdot K)}')
    t = re.sub(r'~(s|år)\^-1', r'\\ \\mathrm{\1^{-1}}', t)
    t = re.sub(r'~([A-Za-zåäöΩμ°/·^0-9]+)', enhet, t)
    t = re.sub(r'(?<=\d),(?=\d)', '{,}', t)
    return re.sub(r'(?<=\d) (?=\d{3}(?!\d))', r'\\,', t)


def text(t):
    return re.sub(r'\\\((.*?)\\\)', lambda m: r'\(' + tex(m.group(1)) + r'\)', t)


def las(fil):
    kort, uid, del_ = {}, None, None
    for rad in open(fil, encoding='utf-8').read().split('\n'):
        rad = rad.strip()
        if not rad:
            continue
        if rad.startswith('## '):
            uid, del_ = rad[3:], ''
            assert uid not in kort, uid
            kort[uid] = {'led': {}, 'delar': {}}
            continue
        k = kort[uid]
        if m := re.fullmatch(r'\?([a-h]?) (.+)', rad):
            k['led'][m.group(1)] = m.group(2)
            continue
        if rad == 'ihop':
            k['ihop'] = True
            continue
        if re.fullmatch(r'd( [a-h])+', rad):
            k['delkort'] = rad[2:].split()
            continue
        if m := re.fullmatch(r'([a-h])\)', rad):
            del_ = m.group(1)
            assert del_ not in k['delar'], (uid, del_)
            k['delar'][del_] = {'steg': []}
            continue
        d = k['delar'].setdefault(del_, {'steg': []})
        if rad.startswith('# '):
            d['steg'].append((rad[2:], []))
        elif rad.startswith('=d '):
            d['delsvar'] = rad[3:]
        elif rad.startswith('= '):
            d['svar'] = rad[2:]
        else:
            d['steg'][-1][1].append(rad)
    return kort


def rad_html(rad, figurer):
    if rad == '[F]':
        return '<p>' + figurer.pop(0) + '</p>'
    if rad.startswith('<table'):
        return rad
    if rad.startswith('$ '):
        return r'<div class="facit-matte">\[' + tex(rad[2:]) + r'\]</div>'
    return '<p>' + text(rad) + '</p>'


def lista(d, figurer):
    figurer = list(figurer)
    return ('<ol class="facit-steglista" role="list">' + ''.join(
        '<li><p class="facit-rubrik">' + text(r) + '</p>' + ''.join(rad_html(x, figurer) for x in inne) + '</li>'
        for r, inne in d['steg']) + '</ol>')


def svarsrad(svar):
    return '<p class="facit-svar"><strong>Svar:</strong> ' + svar + '</p>'


SVAR = re.compile(r'<p class="facit-svar"><strong>Svar:</strong> (.*?)</p>', re.S)


def bygg(q, k):
    figurer = re.findall(r'<svg.*?</svg>', q['s'], re.S)
    anvand = sum(x == '[F]' for d in k['delar'].values() for _, inne in d['steg'] for x in inne)
    assert anvand == len(figurer), (q['id'], 'figurer', anvand, len(figurer))
    gamla = SVAR.findall(q['s'])
    # Steg före a) gäller alla delar. De står en gång på arbetsbladet och först i varje delkort.
    gemensam = k['delar'].pop('') if len(k['delar']) > 1 and '' in k['delar'] else {'steg': []}
    ihop = k.get('ihop')
    assert ihop or 'svar' not in gemensam and '[F]' not in repr(gemensam), (q['id'], 'gemensam del')
    # Kort med a) och b) men utan delkort kan ha haft ett enda svar för allt. Då måste varje del få ett nytt.
    assert not ihop or len(gamla) == 1 or 'svar' in gemensam, (q['id'], 'ihop utan svar')
    assert (not ihop and len(gamla) == len(k['delar'])) or all('svar' in d for d in k['delar'].values()), (q['id'], 'delar', len(gamla), list(k['delar']))
    delar, delkort = [], k.get('delkort') or list(k['delar'])
    assert not q.get('spelDelar') or len(q['spelDelar']) == len(delkort), (q['id'], 'delkort', len(q['spelDelar']))
    for i, (m, d) in enumerate(k['delar'].items()):
        assert m == ('' if len(k['delar']) == 1 else 'abcdefgh'[i]), (q['id'], m)
        svar = text(d['svar'] if 'svar' in d else gamla[i])
        inne = lista(d, figurer) + svarsrad(svar)
        delar.append(inne if not m else '<div class="facit-del"><span class="facit-mark">' + m
                     + ')</span><div class="facit-arbete">' + inne + '</div></div>')
        if q.get('spelDelar') and m in delkort:
            kort = q['spelDelar'][delkort.index(m)]
            # Ett flervalskorts svar ska vara det rätta alternativet. Därför behålls det om inget nytt står i texten.
            eget = SVAR.findall(kort['s']) if kort.get('alternativ') and 'delsvar' not in d else []
            kort['s'] = ('<div class="facit-v2 facit-stegvis">' + lista({'steg': gemensam['steg'] + d['steg']}, figurer)
                         + svarsrad(text(d.get('delsvar', eget[0] if len(eget) == 1 else svar))) + '</div>')
    if ihop:
        alla = {'steg': gemensam['steg'] + [x for d in k['delar'].values() for x in d['steg']]}
        q['s'] = '<div class="facit-v2 facit-stegvis">' + lista(alla, figurer) + svarsrad(text(gemensam['svar'] if 'svar' in gemensam else gamla[0])) + '</div>'
    else:
        q['s'] = '<div class="facit-v2 facit-stegvis">' + (lista(gemensam, []) if gemensam['steg'] else '') + ''.join(delar) + '</div>'
    for m, t in k['led'].items():
        ny = '<p>' + text(t) + '</p>'
        if m:
            q['spelDelar'][delkort.index(m)]['ledtrad'] = ny
        else:
            q['ledtrad'] = ny
    return q


def varden(fil, skriv):
    ra = open(fil, encoding='utf-8', newline='').read()
    src, n = ra.replace('\r\n', '\n'), 0
    spann = objektspann(src)
    for uid, byten in sorted(VARDEN.items(), key=lambda x: -spann[x[0]][0]):  # bakifrån, så att platserna före gäller
        a, b = spann[uid]
        obj = src[a:b]
        for gammal, ny in byten:
            if ny in obj:
                continue
            assert obj.count(gammal) == 1, (uid, gammal, obj.count(gammal))
            obj, n = obj.replace(gammal, ny), n + 1
        src = src[:a] + obj + src[b:]
    print('värden:', n)
    if skriv and n:
        open(fil, 'w', encoding='utf-8', newline='').write(src.replace('\n', '\r\n') if '\r\n' in ra else src)


def main():
    arg = sys.argv[1:]
    visa = arg[arg.index('--visa') + 1:] if '--visa' in arg else []
    omr = [a for a in (arg[:arg.index('--visa')] if visa else arg) if not a.startswith('--')]
    filer = [os.path.join(HÄR, f'fy1-rubriker-{o}-2026-12-21.txt') for o in omr] or sorted(
        glob.glob(os.path.join(HÄR, 'fy1-rubriker-*-2026-12-21.txt')))
    k = Strangbyte('fy1')
    for fil in filer:
        kort = las(fil)
        print(os.path.basename(fil), len(kort))
        for uid, v in kort.items():
            k.byt(bygg(k.kopia(uid), v))
            if uid in visa:
                print(k.nya[uid]['s'])
    k.spara('--skriv' in arg)
    varden(k.fil, '--skriv' in arg)


if __name__ == '__main__':
    main()
