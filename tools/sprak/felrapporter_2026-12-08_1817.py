"""Felrapporter 2026-12-08 18:17: Ma2 2.569 och 1.1133, Ma3 3.116 och 4.189."""
import json, re

UL = ''  # körs från repots rot


def las(fil):
    s = open(UL + fil, encoding='utf-8', newline='').read()
    i, j = s.index('['), s.rindex(']') + 1
    return s, i, j, json.loads(s[i:j])


def dumpa(obj, stil):
    if stil == 'kompakt':
        return json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    return json.dumps(obj, ensure_ascii=False, indent=2).replace('\n', '\n  ')


def skriv(fil, s, i, j, bank):
    # Byt bara ut de ändrade uppgiftsobjekten och behåll varje objekts egen JSON-stil.
    gammal = {t['id']: t for t in json.loads(s[i:j])}
    dec = json.JSONDecoder()
    for t in bank:
        if t == gammal[t['id']]:
            continue
        k = [mt.start() for mt in re.finditer(r'"id": ?"' + re.escape(t['id']) + '"', s)]
        assert len(k) == 1, t['id']
        start = s.rindex('{', 0, k[0])
        obj, slut = dec.raw_decode(s, start)
        assert obj['id'] == t['id']
        rå = s[start:slut]
        stil = 'kompakt' if '\n' not in rå else 'indrag'
        assert dumpa(obj, stil) == rå, ('stil', t['id'])
        s = s[:start] + dumpa(t, stil) + s[slut:]
    open(UL + fil, 'w', encoding='utf-8', newline='').write(s)


def uppg(bank, id_):
    [t] = [t for t in bank if t['id'] == id_]
    return t


def facit(steg, svar):
    li = ''.join(f'<li><p class="facit-rubrik">{r}</p>{inne}</li>' for r, inne in steg)
    return (f'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">{li}</ol>'
            f'<p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


def m(tex):
    return f'<div class="facit-matte">\\[{tex}\\]</div>'


def p(txt):
    return f'<p>{txt}</p>'


# ------------------------------------------------------------------ Ma2
s, i, j, bank = las('uppgifterma2.js')

t = uppg(bank, '2.569')
assert t['rättSvar'] == 'x*(x+3)'
t['svarFormat'] = 'uttryck'
t['svarEnhet'] = 'cm²'
t['s'] = facit([
    ('Rektangelns area: \\(\\text{area}=\\text{längd}\\cdot\\text{bredd}\\)', m('x\\cdot(x+3)=x(x+3)')),
    ('Utan parentes: multiplicera in \\(x\\)', m('x(x+3)=x^2+3x')),
], 'Arean är \\(x(x+3)\\) cm², alltså \\(x^2+3x\\) cm².')

t = uppg(bank, '1.1133')
assert t['rättSvar'] == 'V=2500-40t'
t['t'] = ('<p>En vattentank innehåller 2,5 m³ vatten. Tanken töms med 40 liter per minut.</p>'
          '<p>Skriv en formel för volymen \\(V\\) liter vatten som finns kvar i tanken efter \\(t\\) minuter.</p>')
t['s'] = facit([
    ('Gör om startvolymen till liter', m('2{,}5\\ \\text{m}^3=2\\,500\\ \\text{liter}')),
    ('Linjär funktion: \\(V=kt+m\\)', p('Startvärdet är \\(m=2\\,500\\) liter. Volymen minskar med 40 liter per minut, så \\(k=-40\\).')
     + m('V=-40t+2500=2500-40t')),
], '\\(V=2500-40t\\)')
skriv('uppgifterma2.js', s, i, j, bank)

# ------------------------------------------------------------------ Ma3
s, i, j, bank = las('uppgiftermato1.js')

t = uppg(bank, '3.116')
assert t['rättSvar'] == [13, 26] and t['svarsstruktur'] == 'ordnad'
INK = '#172b3a'
fig = ('<span class="fig smal"><svg xmlns="http://www.w3.org/2000/svg" width="340" height="220" viewBox="0 0 340 220" role="img" '
       'aria-label="En rektangulär hage intill en vägg. Väggen är hagens övre sida. De två sidorna som går ut från väggen heter x '
       'och sidan som är parallell med väggen heter y. De tre sidorna med stängsel är streckade.">'
       '<rect x="1" y="1" width="338" height="218" rx="10" fill="#fff" stroke="#dce4ed"/>'
       f'<rect x="40" y="30" width="260" height="14" fill="#c9ccd1" stroke="{INK}" stroke-width="2"/>'
       f'<text x="170" y="24" font-family="Arial,sans-serif" font-size="15" text-anchor="middle" fill="{INK}" font-weight="bold">vägg</text>'
       '<rect x="80" y="44" width="180" height="120" fill="#eef7ec"/>'
       f'<path d="M80 44 L80 164 L260 164 L260 44" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 5"/>'
       f'<text x="66" y="110" font-family="Arial,sans-serif" font-size="17" font-style="italic" text-anchor="end" fill="{INK}">x</text>'
       f'<text x="274" y="110" font-family="Arial,sans-serif" font-size="17" font-style="italic" text-anchor="start" fill="{INK}">x</text>'
       f'<text x="170" y="188" font-family="Arial,sans-serif" font-size="17" font-style="italic" text-anchor="middle" fill="{INK}">y</text>'
       '<text x="170" y="110" font-family="Arial,sans-serif" font-size="14" text-anchor="middle" fill="#4a5b6a">hage</text>'
       '</svg></span>')
t['t'] = ('<p>En rektangulär hage byggs intill en lång rak vägg. Bara de tre övriga sidorna ska ha stängsel, och det finns 52 m stängsel.</p>'
          + fig +
          '<p>Bestäm med derivata de sidlängder som ger största möjliga area. Ange längden \\(x\\) av sidorna som går ut från väggen '
          'och längden \\(y\\) av sidan som är parallell med väggen.</p>')
t['svarEtiketter'] = ['x (sidorna ut från väggen)', 'y (sidan parallell med väggen)']
t['s'] = facit([
    ('Stängselvillkoret: \\(2x+y=52\\)', p('Två sidor med längden \\(x\\) går ut från väggen och en sida med längden \\(y\\) är parallell med den.')
     + m('y=52-2x')),
    ('Arean: \\(A=x\\cdot y\\)', m('A(x)=x(52-2x)=52x-2x^2') + p('Sidlängderna måste vara positiva, så \\(0&lt;x&lt;26\\).')),
    ('Största arean där derivatan är noll: \\(A\'(x)=0\\)', m('A\'(x)=52-4x=0\\quad\\Rightarrow\\quad x=13')),
    ('Andraderivatan visar att det är ett maximum: \\(A\'\'(x)=-4\\)', p('\\(A\'\'(x)\\) är negativ, så \\(x=13\\) ger den största arean.')),
    ('Sidan parallell med väggen: \\(y=52-2x\\)', m('y=52-2\\cdot13=26')),
], '\\(x=13\\) m (sidorna ut från väggen) och \\(y=26\\) m (sidan parallell med väggen).')

t = uppg(bank, '4.189')
gammal = t['t']
assert gammal.count('currentColor') == 10, gammal.count('currentColor')
ny = gammal.replace('currentColor', INK)
for a, b in [('stroke-width="1.5"', 'stroke-width="2"'), ('stroke-width="1.3"', 'stroke-width="2.2"'),
             ('r="96" fill="none" stroke="#172b3a" stroke-width="2"', 'r="96" fill="none" stroke="#172b3a" stroke-width="2.6"'),
             ('stroke-width="2.5"', 'stroke-width="3.2"'), ('font-size="14"', 'font-size="16"'), ('font-size="13"', 'font-size="15"')]:
    assert a in ny, a
    ny = ny.replace(a, b)
t['t'] = ny
t['svarsstruktur'] = 'mängd'  # 45° och 225° i valfri ordning
skriv('uppgiftermato1.js', s, i, j, bank)
print('klart')
