"""Felrapport Ma3 1.65 och 1.54 (2026-12-07): ”Funktionen ges av …” och ”Funktionen f ges av …” låter konstigt och
maskinskrivet. Läraren skriver själv ”För funktionen f gäller att f(x) = …” och ”Bestäm f(−3) då f(x) = …”
(korpus.json). Skriptet byter alla förekomster i Ma3 (uppgiftermato1.js), i t, spelIntro och delkortens t:

  1. ”Funktionen ges av \\(f(x)=E\\). Bestäm \\(X\\).” (ensamt stycke)  ->  ”Bestäm \\(X\\) då \\(f(x)=E\\).”
  2. annars ”Funktionen (f) ges av ”  ->  ”För funktionen f gäller att ” (funktionens namn tas ur formeln)

Bara text före och efter frasen lämnas orörd. Facit ändras inte.

  python tools/sprak/ma3_funktionen_ges_av_2026-12-07.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
FIL = ROT / 'uppgiftermato1.js'

FRAS = re.compile(r'Funktionen (?:\\\(([a-zA-Z])\\\) )?ges av\s*')
NAMN = re.compile(r'^(?:\\\(|\\\[)\s*([a-zA-Z])\s*\(')
KORT = re.compile(r'<p>Funktionen (?:\\\([a-zA-Z]\\\) )?ges av (\\\((?:(?!\\\)).)*\\\))\.\s*Bestäm (\\\((?:(?!\\\)).)*\\\))\.</p>')


M = r'((?:(?!\\\)).)*)'  # innehållet i en inline-formel
TANG = re.compile(r'<p>Funktionen (?:\\\(f\\\) )?ges av \\\(f\(x\)=' + M + r'\\\)\.\s*Tangenten dras vid \\\(x=' + M
                  + r'\\\)\.\s*(.*?)</p>')
KONST = re.compile(r'(?:Vilket värde har tangentens konstantterm \\\(m\\\) i formen|Bestäm tangentens konstantterm \\\(m\\\) i'
                   r'(?: formen)?|Bestäm konstanttermen \\\(m\\\) i tangentens ekvation) \\\(y=kx\+m\\\)[.?]')
NOLL = re.compile(r'Bestäm det största positiva nollstället till derivatan\.')


def tangent(mo):
    """3. ”Tangenten dras vid x = a” -> lärarens ”Vi drar en tangent till kurvan y = … i den punkt där x = a”."""
    rest = KONST.sub(r'Tangentens ekvation kan skrivas \\(y=kx+m\\). Bestäm \\(m\\).', mo.group(3))
    rest = rest.replace('Bestäm tangentens skärning med y-axeln.',
                        'Bestäm y-koordinaten för tangentens skärningspunkt med y-axeln.')
    return f'<p>Vi drar en tangent till kurvan \\(y={mo.group(1)}\\) i den punkt där \\(x={mo.group(2)}\\). {rest}</p>'


def skriv_om(t, logg, id_, falt):
    if not t or not FRAS.search(t):
        return t
    ny = TANG.sub(tangent, t)
    # 4. ”det största positiva nollstället till derivatan” -> en ekvation att lösa
    ny = NOLL.sub(r"Lös ekvationen \\(f'(x)=0\\). Ange den största lösningen." if id_ != '2.513'
                  else r"Lös ekvationen \\(f'(x)=0\\).", ny)
    ny = KORT.sub(lambda mo: f'<p>Bestäm {mo.group(2)} då {mo.group(1)}.</p>', ny)

    def ers(mo):
        namn = mo.group(1)
        rest = ny[mo.end():]
        if not namn:
            m2 = NAMN.match(re.sub(r'^(\s*</?[a-z][^>]*>\s*)+', '', rest))
            namn = m2.group(1) if m2 else None
        if not namn:
            logg.append(f'{id_} {falt}: hittar inget funktionsnamn')
            return mo.group(0)
        return f'För funktionen \\({namn}\\) gäller att' + ('' if rest.startswith('<') else ' ')
    ny = FRAS.sub(ers, ny)
    return ny


def main():
    src = FIL.read_text(encoding='utf-8')
    i0, i1 = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i0:i1])
    logg, andrade = [], []
    for q in bank:
        fore = json.dumps(q, ensure_ascii=False)
        q['t'] = skriv_om(q.get('t'), logg, q['id'], 't')
        if q.get('spelIntro'):
            q['spelIntro'] = skriv_om(q['spelIntro'], logg, q['id'], 'spelIntro')
        for d in q.get('spelDelar') or []:
            if d.get('t'):
                d['t'] = skriv_om(d['t'], logg, q['id'], 'del ' + d.get('etikett', ''))
        if json.dumps(q, ensure_ascii=False) != fore:
            andrade.append(q)
    vis = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<svg[\s\S]*?</svg>', ' ', h or ''))).strip()
    for q in andrade:
        print(q['id'], '|', vis(q['t'])[:200])
    print(len(andrade), 'uppgifter ändrade')
    for r in logg:
        print('OBS', r)
    kvar = [q['id'] for q in bank if FRAS.search(json.dumps({k: q.get(k) for k in ('t', 'spelIntro', 'spelDelar')}, ensure_ascii=False).replace('\\\\', '\\'))]
    print('kvar:', kvar)
    if '--skriv' in sys.argv:
        sys.path.insert(0, str(ROT / 'tools'))
        sys.path.insert(0, str(ROT / 'tools' / 'sprak'))
        import bankobjekt as B
        import bank_ersatt_exakt as E
        B.skriv(FIL, E.ersatt(src, {q['id']: q for q in andrade}))
        print('skrivet')


if __name__ == '__main__':
    main()
