r"""Fy1 3.153: "\tau<T<…" i en formel lästes som en HTML-tagg, så att resten av formeln försvann (fas 5, omgång 13, 2026-12-22).

  python -X utf8 tools/mindre-an-2026-12-22.py [--skriv]
"""
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402


def lt(x):
    if isinstance(x, str):
        return re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', lambda m: re.sub(r'<(?=T<)|(?<=T)<', r'\\lt ', m[0]), x, flags=re.S)
    if isinstance(x, list):
        return [lt(y) for y in x]
    return {k: lt(y) for k, y in x.items()} if isinstance(x, dict) else x


k = Strangbyte('fy1')
k.byt(lt(k.kopia('3.153')))
k.spara('--skriv' in sys.argv)
