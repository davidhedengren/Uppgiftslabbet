"""Ma3c trigonometriska ekvationer, språkgenomläsning 2026-12-07 (agent/MA3_TRIG_EKVATIONER_2026-12-07.md).

NP Ma3c och lärarens prov skriver ”Lös ekvationen sin x = 0,5 för 0° ≤ x < 360°”. De äldsta korten hade
intervallet först, kolon och ekvationen i ett eget stycke med punkt (4.31, 4.36, 4.41, 4.46, 4.159, 4.162, 4.202).
4.212 och 4.214 började två meningar med ”Figuren visar”, 4.238 och 4.239 hade ”Använd enhetscirkeln eller graferna
…” och svarsinstruktionen ”Ange med en decimal” i uppgiftstexten (flyttad till kgInstruktion). ”befinner sig” blir
”är” (4.582, 4.607). Bara uppgiftstexten ändras, aldrig facit eller svar.

  python tools/sprak/byt_falt.py mato1 tools/sprak/omskr/ma3c_trig_ekvationer_2026-12-07.py [--skriv]
"""

INT = r'\(0^\circ\le x\lt360^\circ\)'
GAMMAL = r'<p>Lös ekvationen i intervallet \(0^\circ\le x&lt;360^\circ\):</p>'
GAMMAL2 = r'<p>Lös i intervallet \(0^\circ\le x&lt;360^\circ\):</p>'


def ekv(gammal_intro, gammal_ekv, ny_ekv, intervall=INT):
    """Intervallet först med kolon → ”Lös ekvationen … för intervallet.”"""
    return (gammal_intro + gammal_ekv, rf'<p>Lös ekvationen \({ny_ekv}\) för {intervall}.</p>')


BYT = {
    '4.31': [ekv(GAMMAL, r'<p>\[\sin x=\frac{1}{2}.\]</p>', r'\sin x=\dfrac{1}{2}')],
    '4.36': [ekv(GAMMAL, r'<p>\[\cos x=- \frac{1}{2}.\]</p>', r'\cos x=-\dfrac{1}{2}')],
    '4.41': [ekv(GAMMAL, r'<p>\[\sin x=\frac{\sqrt{2}}{2}.\]</p>', r'\sin x=\dfrac{\sqrt{2}}{2}')],
    '4.46': [ekv(GAMMAL, r'<p>\[\cos x=0.\]</p>', r'\cos x=0')],
    '4.159': [ekv(GAMMAL2, r'<p>\[\sin x=-\frac12.\]</p>', r'\sin x=-\dfrac12')],
    '4.162': [ekv(GAMMAL2, r'<p>\[\cos x=\frac{\sqrt2}{2}.\]</p>', r'\cos x=\dfrac{\sqrt2}{2}')],
    '4.202': [ekv(r'<p>Lös i intervallet \(0^\circ\le x\le360^\circ\):</p>', r'<p>\[\cos x=-\frac{\sqrt3}{2}.\]</p>',
                  r'\cos x=-\dfrac{\sqrt3}{2}', r'\(0^\circ\le x\le360^\circ\)')],
    '4.212': [(r'<p>Figuren visar att \(\cos65^\circ\approx0{,}42\). Bestäm de två vinklar \(v\) där \(0^\circ\le v\le360^\circ\) som uppfyller \(\cos v\approx-0{,}42\).</p>',
               r'<p>I figuren syns att \(\cos65^\circ\approx0{,}42\). Bestäm de två vinklar \(v\), där \(0^\circ\le v\le360^\circ\), för vilka \(\cos v\approx-0{,}42\).</p>')],
    '4.214': [(r'<p>Figuren visar att \(\sin70^\circ\approx0{,}94\). Bestäm de två vinklar \(v\) där \(0^\circ\le v\le360^\circ\) som uppfyller \(\sin v\approx0{,}94\).</p>',
               r'<p>I figuren syns att \(\sin70^\circ\approx0{,}94\). Bestäm de två vinklar \(v\), där \(0^\circ\le v\le360^\circ\), för vilka \(\sin v\approx0{,}94\).</p>')],
    '4.238': [(r'<p>Använd enhetscirkeln eller graferna till sinus och cosinus för att lösa \(\sin v=0{,}62\) i intervallet \(0^\circ\le v\le360^\circ\). Ange med en decimal.</p>',
               r'<p>Lös ekvationen \(\sin v=0{,}62\) för \(0^\circ\le v\le360^\circ\).</p>')],
    '4.239': [(r'<p>Använd enhetscirkeln eller graferna till sinus och cosinus för att lösa \(\cos v=-0{,}35\) i intervallet \(0^\circ\le v\le360^\circ\). Ange med en decimal.</p>',
               r'<p>Lös ekvationen \(\cos v=-0{,}35\) för \(0^\circ\le v\le360^\circ\).</p>')],
    '4.409': [(r'\(\sin x=\sqrt3/2\)', r'\(\sin x=\dfrac{\sqrt3}{2}\)')],
    '4.495': [(r'<p>Lös \(\cos x=1\)', r'<p>Lös ekvationen \(\cos x=1\)')],
    '4.582': [('befinner sig \\(h(v)', 'är \\(h(v)')],
    '4.605': [(r'<p>Bestäm alla vinklar \(x\) som uppfyller \(2\cos x+0{,}6=0\), där \(0^\circ\le x\lt360^\circ\).</p>',
               r'<p>Lös ekvationen \(2\cos x+0{,}6=0\) för \(0^\circ\le x\lt360^\circ\).</p>')],
    '4.607': [('befinner sig \\(h(v)', 'är \\(h(v)')],
}

KG = {
    '4.238': {'': 'Svara med en decimal.'},
    '4.239': {'': 'Svara med en decimal.'},
}
