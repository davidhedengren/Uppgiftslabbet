"""Gemensamma hjälpfunktioner för skripten som byter tal i dubblettkort (tools/sprak/omskr/mato1_dubbletter_*.py)."""
from kortbyte import Kortbyte

k = Kortbyte('mato1')


def facit(steg, svar):
    """Facit-v2-steglista. Varje steg är (rubrik, matte) där matte är en sträng eller en lista; en post som börjar
    med '<' läggs in som html, övriga som visad formel."""
    def li(r, m):
        mm = m if isinstance(m, (list, tuple)) else [m]
        return (f'<li><p class="facit-rubrik">{r}</p>'
                + ''.join(z if z.startswith('<') else f'<div class="facit-matte">\\[{z}\\]</div>' for z in mm)
                + '</li>')
    return (f'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
            f'{"".join(li(r, m) for r, m in steg)}</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


def arbete(rader, ram=False):
    """Facit utan svarsrad för resonemangskort: en punkt per rad, med eller utan facit-arbete-ram."""
    ol = '<ol class="facit-steglista" role="list">' + ''.join(f'<li><p>{r}</p></li>' for r in rader) + '</ol>'
    return '<div class="facit-v2 facit-stegvis">' + (f'<div class="facit-arbete">{ol}</div>' if ram else ol) + '</div>'


def andra(uid, gammal_t, **falt):
    """Skriv om kortet uid om texten fortfarande är gammal_t. delar={etikett: {...}} uppdaterar spelDelar."""
    q = k.kopia(uid)
    if q['t'] == falt['t']:
        return
    assert q['t'] == gammal_t, uid
    delar = falt.pop('delar', None)
    q.update(falt)
    if delar:
        for d in q['spelDelar']:
            d.update(delar[d['etikett']])
    k.byt(q)
