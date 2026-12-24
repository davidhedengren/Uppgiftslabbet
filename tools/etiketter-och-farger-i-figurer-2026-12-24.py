r"""Kvalitetslyftet omgång 262: etiketter, färger och ord i enstaka figurer.

- Ma1, nio kort: vektorns namn stod på en axel eller på en siffra. Det står nu på andra sidan om pilen.
- Ma1 4.62: "vattenyta" korsades av linorna. 5.74: de två grupperna hade nästan samma blå färg.
- Ma1 6.90: "a×b" lästes som en area. Fy1 7.47: enheten kJ/(kg·K). Fy2 2.95: "vägskillnad" i figur och fråga.

    python -X utf8 tools/etiketter-och-farger-i-figurer-2026-12-24.py [--skriv]
"""
import glob
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)
from ersatt import ersatt  # noqa: E402

# kort: (vektor, x och y där namnet stod)
VEKTOR = {
    '4.07': ('v', '103.2', '129.9'), '4.163': ('b', '201.7', '167.4'), '4.235': ('b', '101.5', '116.2'),
    '4.25': ('u', '210.1', '234.8'), '4.486': ('v', '135.1', '161.8'), '4.487': ('v', '70.7', '102.8'), '4.506': ('u', '72.8', '129.9'),
    '4.515': ('v', '135.1', '161.8'), '4.516': ('v', '102.3', '106.8'),
}
FIGUR = {
    ('ma1', '4.62'): [
        ('<text stroke="#fff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-size="13.84" x="35" y="87"', '<text font-size="13.84" x="305" y="90"'),
        ('två fiskelinor med korrekt markerade vinklar', 'Två fiskelinor går från samma punkt, 1,0 m över vattenytan, ner till samma djup d under ytan. '
         'Den kortare linan x bildar vinkeln 38° med vågrät riktning. Den längre linan x + 12 bildar vinkeln 24°.')],
    ('ma1', '5.74'): [
        ('#3F7FB8', '#C8641B'), ('cx="322" cy="37"', 'cx="312" cy="145"'), ('x="332" y="41"', 'x="322" y="149"'),
        ('cx="322" cy="55"', 'cx="312" cy="163"'), ('x="332" y="59"', 'x="322" y="167"'),
        ('två grupper där trenden inom grupperna skiljer sig från den samlade trenden',
         'Punktdiagram med två grupper. Grupp A har punkterna (1, 8), (2, 7), (3, 6) och (4, 5). Grupp B har punkterna (6, 18), (7, 17), (8, 16) och (9, 15).')],
    ('ma1', '6.90'): [('>tre lika rektanglar a×b<', '>tre lika rektanglar<')],
    ('fy1', '7.47'): [('kJ/(kg K)', 'kJ/(kg·K)')],
    ('fy2', '2.95'): [('Gångvägsskillnad', 'Vägskillnad'), ('gångvägsskillnaden', 'vägskillnaden')],
}
TEXT = {('fy2', '2.95'): [('Mellan A och B ökar skillnaden mellan de två gångvägarna med 0,80 m.', 'Mellan A och B ökar vägskillnaden till högtalarna med 0,80 m.')]}


def andra_sidan(svg, namn, x, y):
    """Spegla vektorns namn i den pil som ligger närmast."""
    m = re.search(rf'<text x="{re.escape(x)}" y="{re.escape(y)}"[^>]*>{namn}</text><path d="M([\d.-]+) ([\d.-]+) h', svg)
    if not m:
        return svg
    px, py = float(x), float(y) - 8
    bast = None
    for a in re.finditer(r'<line x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)" stroke="#\w+" stroke-width="3"/>', svg):
        x1, y1, x2, y2 = map(float, a.groups())
        t = ((px - x1) * (x2 - x1) + (py - y1) * (y2 - y1)) / ((x2 - x1) ** 2 + (y2 - y1) ** 2)
        fx, fy = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
        d = (px - fx) ** 2 + (py - fy) ** 2
        if 0 <= t <= 1 and (bast is None or d < bast[0]):
            bast = (d, 2 * (fx - px), 2 * (fy - py))
    _, dx, dy = bast
    nytt = m[0].replace(f'x="{x}" y="{y}"', f'x="{float(x) + dx:.1f}" y="{float(y) + dy:.1f}"')
    nytt = nytt.replace(f'M{m[1]} {m[2]} h', f'M{float(m[1]) + dx:.1f} {float(m[2]) + dy:.1f} h')
    return svg.replace(m[0], nytt)


def ny_figur(kurs, uid, svg):
    if kurs == 'ma1' and uid in VEKTOR:
        return andra_sidan(svg, *VEKTOR[uid])
    for gammalt, nytt in FIGUR.get((kurs, uid), ()):
        svg = svg.replace(gammalt, nytt)
    return svg


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    listor = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya, antal = dict(listor), 0
    kort = [('ma1', u) for u in VEKTOR] + list(FIGUR)
    for kurs in ('ma1', 'fy1', 'fy2'):
        k = cirklar.Strangbyte(kurs)
        for uid in [u for c, u in kort if c == kurs]:
            def byt(svg):
                ny = ny_figur(kurs, uid, svg)
                if ny != svg:
                    for f in nya:
                        nya[f] = nya[f].replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ny)} |')
                return ny
            q = k.kopia(uid)
            ny = cirklar.ga(q, byt)
            if (kurs, uid) in TEXT:
                ersatt(ny, TEXT[kurs, uid])
            if ny != q or ny != k.Q[uid]:
                q.clear()
                q.update(ny)
                k.byt(q)
                antal += 1
        k.spara(skriv)
    if skriv:
        for f, text in nya.items():
            if text != listor[f]:
                open(f, 'w', encoding='utf-8', newline='').write(text)
    print('klart:' if skriv else 'förhandsvisning:', antal, 'kort')
