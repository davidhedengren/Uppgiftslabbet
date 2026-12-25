#!/usr/bin/env python3
"""AI 4.112–4.121: beslutsträden ritas som träd i stället för att räknas upp i text.

Apträdet (4.112–4.117) är samma träd som i lärarens presentation ”Beslutsträd med apor”:
Öppen mun? → Bär den något? → Något öga öppet?. Huspristrädet (4.118–4.121) frågar om ytan
och sedan om garage. Regler och svar är oförändrade; bara uppställningen byts.
Idempotent. Kör: python3 tools/sprak/ai_beslutstrad_figur_2026-12-25.py [--skriv]
"""
import json
import sys

BANK = 'uppgifterai.js'

FRAGA = 'fill="#dbeafe" stroke="#1d4ed8"'
LOV = 'fill="#fef3c7" stroke="#b45309"'


def ruta(cx, y, b, text, stil, storlek=15):
    x = cx - b / 2
    return (f'<rect x="{x:g}" y="{y}" width="{b}" height="36" rx="8" {stil} stroke-width="2"/>'
            f'<text x="{cx}" y="{y + 23}" text-anchor="middle" font-size="{storlek}" '
            f'font-weight="bold" fill="#111827">{text}</text>')


def kant(x1, y1, x2, y2, etikett):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    if x2 < x1:
        lbl = f'<text x="{mx - 6:g}" y="{my - 5:g}" text-anchor="end" font-size="14" font-weight="bold" fill="#7c3aed">{etikett}</text>'
    else:
        lbl = f'<text x="{mx + 6:g}" y="{my - 5:g}" text-anchor="start" font-size="14" font-weight="bold" fill="#7c3aed">{etikett}</text>'
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#64748b" stroke-width="2"/>' + lbl


def svg(bredd, hojd, beskrivning, innehall):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {bredd} {hojd}" role="img" '
            f'aria-label="{beskrivning}" style="width:100%;max-width:{bredd}px;height:auto">'
            f'<title>{beskrivning}</title>{innehall}</svg>')


APTRAD = svg(380, 312,
    'Beslutsträd. Är munnen öppen? Ja: bits. Nej: Bär apan något? Ja: bits inte. '
    'Nej: Är något öga öppet? Ja: bits. Nej: bits inte.',
    kant(120, 46, 50, 96, 'Ja') + kant(120, 46, 220, 96, 'Nej')
    + kant(220, 132, 140, 182, 'Ja') + kant(220, 132, 285, 182, 'Nej')
    + kant(285, 218, 235, 268, 'Ja') + kant(285, 218, 330, 268, 'Nej')
    + ruta(120, 10, 180, 'Är munnen öppen?', FRAGA)
    + ruta(50, 96, 80, 'Bits', LOV)
    + ruta(220, 96, 170, 'Bär apan något?', FRAGA)
    + ruta(140, 182, 90, 'Bits inte', LOV)
    + ruta(285, 182, 180, 'Är något öga öppet?', FRAGA)
    + ruta(235, 268, 80, 'Bits', LOV)
    + ruta(330, 268, 90, 'Bits inte', LOV))

HUSTRAD = svg(372, 226,
    'Beslutsträd. Är ytan under 80 m²? Ja: 2 miljoner kr. Nej: Har huset garage? '
    'Ja: 4 miljoner kr. Nej: 3 miljoner kr.',
    kant(170, 46, 66, 96, 'Ja') + kant(170, 46, 250, 96, 'Nej')
    + kant(250, 132, 176, 182, 'Ja') + kant(250, 132, 306, 182, 'Nej')
    + ruta(170, 10, 196, 'Är ytan under 80 m²?', FRAGA)
    + ruta(66, 96, 116, '2 miljoner kr', LOV, 14)
    + ruta(250, 96, 160, 'Har huset garage?', FRAGA)
    + ruta(176, 182, 116, '4 miljoner kr', LOV, 14)
    + ruta(306, 182, 116, '3 miljoner kr', LOV, 14))

APA_GAMMAL = ('<p>I ett spel sorterar ett beslutsträd bilder av apor.</p>'
              '<p>1. Är munnen öppen? Ja → bits. Nej → gå till fråga 2.</p>'
              '<p>2. Bär apan något? Ja → bits inte. Nej → gå till fråga 3.</p>'
              '<p>3. Är något öga öppet? Ja → bits. Nej → bits inte.</p>')
APA_NY = '<p>I ett spel sorterar ett beslutsträd bilder av apor.</p>' + APTRAD

HUS_GAMMAL = ('<p>Ett beslutsträd uppskattar huspriser. Hus under 80 m² får priset 2 miljoner kronor. '
              'För hus på minst 80 m² blir priset 4 miljoner med garage och 3 miljoner utan.</p>')
HUS_NY = '<p>Ett beslutsträd uppskattar huspriser.</p>' + HUSTRAD


def main():
    skriv = '--skriv' in sys.argv
    src = open(BANK, encoding='utf-8', newline='').read()
    a, b = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[a:b])
    U = {u['id']: u for u in bank}
    for n in range(112, 122):
        u = U[f'4.{n}']
        gammal, ny = (APA_GAMMAL, APA_NY) if n <= 117 else (HUS_GAMMAL, HUS_NY)
        if gammal in u['t']:
            u['t'] = u['t'].replace(gammal, ny)
        elif '<svg' in u['t'] and not u['t'].startswith(ny):  # tidigare version av figuren
            i, j = u['t'].index('<p>'), u['t'].index('</svg>') + len('</svg>')
            u['t'] = ny + u['t'][j:]
        assert u['t'].startswith(ny) and u['t'].count('<svg') == 1, u['id']
    ut = src[:a] + json.dumps(bank, ensure_ascii=False, indent=2) + src[b:]
    if skriv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)
    print(f'10 beslutsträd. Ändrad: {ut != src}')


if __name__ == '__main__':
    main()
