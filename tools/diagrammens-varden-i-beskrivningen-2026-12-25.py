"""Omgång 280: diagrammens beskrivningar anger de värden som eleven ska läsa av.

Beskrivningarna står i figurbeskrivningar-2-2026-12-24.txt. Här tas bara
punkten P bort i Ma3c 2.402, där figuren visade den tangeringspunkt som söks.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

k = Strangbyte('mato1')
q = k.kopia('2.402')
for bit in (
    '<circle cx="210.0" cy="205.5" r="4.5" fill="#24262b"/>',
    '<text x="222.0" y="192.5" font-family="Arial" font-size="18.79" font-weight="600" '
    'paint-order="stroke" stroke="#fff" stroke-width="4">P</text>',
):
    q['t'] = q['t'].replace(bit, '')
if q != k.Q['2.402']:
    k.byt(q)
k.spara('--skriv' in sys.argv)
