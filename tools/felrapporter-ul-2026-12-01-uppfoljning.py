"""Uppföljning av Carolin Brinks felrapporter i Uppgiftslabbet (2026-11-25 och 2026-12-01), Ma2.

Användaren 2026-12-01: ”iu rapporterna … var det många fel som finns i fler frågor … t.ex. miniräknare och tydligare
linjer i rutnät?” och ”ja” på förslaget att gå igenom hela Ma2. Rutnätet görs i tools/rutnat-morkare-2026-12-01.py
och prickarna i tools/grafprickar-2026-12-01.py. Här:

1. Ren grafavläsning utan miniräknare (2.06, 2.83, 2.107: ”Behöver inte miniräknare”). Bedömt uppgift för uppgift:
   avläsning och tolkning av en given graf, högst ett enkelt räknesteg i heltal. Algebraiska flerstegsproblem
   (1.329, 2.239, 2.259, 2.327, 2.734, 2.736, 2.740, 2.90) och uppgifter med decimaler eller potenser (2.747,
   2.751, 2.1223, 2.1224, 2.1226, 2.1227) behåller miniräknaren enligt verktygsregeln 2026-10-14.
   1.28, 1.107, 1.129 och 1.226 hade GeoGebra för att läsa av en färdig figur; GeoGebra tas bort (regel 4: en given
   enkel figur kräver inte GeoGebra, och GeoGebra kräver miniräknare).
2. 2.1066 och 2.1067 (som 2.315): tal med heltalsrötter, så att pq-formeln går utan rötter.
3. 4.272 (som 4.2040): välja lådagram till ett datamaterial är E, 1/0/0, träningsnivå 2.

  python tools/felrapporter-ul-2026-12-01-uppfoljning.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

FIL = Path(__file__).resolve().parent.parent / 'uppgifterma2.js'

UTAN_RAKNARE = [
    '1.28', '1.55', '1.107', '1.129', '1.206', '1.216', '1.224', '1.226', '1.228', '1.231', '1.303', '1.304', '1.305',
    '1.675', '1.676', '1.677', '1.678', '1.679', '1.680', '1.681', '1.682', '1.683',
    '1.983', '1.984', '1.985', '1.986', '1.987', '1.989', '1.990', '1.992',
    '2.12', '2.47', '2.52', '2.86', '2.105', '2.140', '2.141', '2.142', '2.144', '2.145', '2.146', '2.244', '2.248',
    '2.260', '2.273', '2.305', '2.306', '2.307', '2.308', '2.309', '2.310', '2.311', '2.312', '2.313', '2.325',
    '2.331', '2.332', '2.359', '2.360', '2.361', '2.363', '2.364', '2.506', '2.507', '2.540', '2.541', '2.554',
    '2.571', '2.580', '2.694', '2.779', '2.783', '6.03']
UTAN_GEOGEBRA = ['1.28', '1.107', '1.129', '1.226']

TEXT = {
    '2.1066': [(r'\(f(x)=x^2-6x+1\)', r'\(f(x)=x^2-6x+5\)')],
    '2.1067': [(r'\(f(x)=x^2+8x+10\)', r'\(f(x)=x^2+8x+12\)'),
               (r'\[f(-4)=16-32+10=-6\]', r'\[f(-4)=16-32+12=-4\]'),
               (r'<strong>Svar:</strong> \(-6\)', r'<strong>Svar:</strong> \(-4\)')],
}
FALT = {
    '2.1067': {'rättSvar': -4},
    '4.272': {'niva': 'E', 'poang': '1/0/0', 'traningsniva': 2},
}


def esc(s):
    return json.dumps(s, ensure_ascii=False)[1:-1]


def satt(span, nyckel, gammal, ny):
    rx = re.compile(r'("%s":\s*)%s(?=\s*[,}\n])' % (re.escape(nyckel), re.escape(json.dumps(gammal, ensure_ascii=False))))
    span, n = rx.subn(lambda m: m.group(1) + json.dumps(ny, ensure_ascii=False), span)
    return span, n


def main():
    src = FIL.read_text(encoding='utf-8')
    fore = json.loads(src[src.index('['):src.rindex(']') + 1])
    F = {q['id']: q for q in fore}
    for i in UTAN_RAKNARE:
        assert F[i]['miniräknare'] is True, i
    dec, pos, delar, sist = json.JSONDecoder(), src.index('[') + 1, [], 0
    berorda = set(UTAN_RAKNARE) | set(TEXT) | set(FALT)
    while True:
        while src[pos] in ' \n\r\t,':
            pos += 1
        if src[pos] == ']':
            break
        obj, slut = dec.raw_decode(src, pos)
        uid = obj['id']
        if uid in berorda:
            span = src[pos:slut]
            if uid in UTAN_RAKNARE:
                span, n = satt(span, 'miniräknare', True, False)
                assert n >= 1, uid
            if uid in UTAN_GEOGEBRA:
                span, n = satt(span, 'geogebra', True, False)
                assert n >= 1, uid
            for gl, ny in TEXT.get(uid, []):
                assert esc(gl) in span, (uid, gl)
                span = span.replace(esc(gl), esc(ny))
            for k, v in FALT.get(uid, {}).items():
                span, n = satt(span, k, obj[k], v)
                assert n == 1, (uid, k)
            delar += [src[sist:pos], span]
            sist = slut
        pos = slut
    ny_src = ''.join(delar) + src[sist:]
    efter = {q['id']: q for q in json.loads(ny_src[ny_src.index('['):ny_src.rindex(']') + 1])}
    andrade = sorted(i for i in F if F[i] != efter[i])
    assert set(andrade) == berorda, set(andrade) ^ berorda
    for i in UTAN_RAKNARE:
        q = efter[i]
        assert q['miniräknare'] is False and q['geogebra'] is False, i
        assert all(d.get('miniräknare') in (None, False) and d.get('geogebra') in (None, False)
                   for d in q.get('spelDelar') or []), i
    print(len(andrade), 'uppgifter:', len(UTAN_RAKNARE), 'utan miniräknare,', len(UTAN_GEOGEBRA), 'utan GeoGebra')
    if '--skriv' in sys.argv:
        FIL.write_text(ny_src, encoding='utf-8', newline='')


if __name__ == '__main__':
    main()
