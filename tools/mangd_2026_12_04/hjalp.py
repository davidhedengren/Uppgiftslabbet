"""Uppgiftsmall för mängdträningen 2026-12-04. Facit och svarstyper återanvänds från ma1_vvs_algebra.hjalp."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ma1_vvs_algebra.hjalp import Alt, M, Num, P, S  # noqa: E402,F401
from ma1_vvs_algebra.hjalp import Flera as _Flera  # noqa: E402


def F(svg):
    """En figur i ett facitsteg, t.ex. en graf med en avläst skärningspunkt (2026-12-08)."""
    return ('f', svg)


def facit_html(steg, svar):
    """Som ma1_vvs_algebra.hjalp.facit_html, men raden ('f', svg) blir en <div class="facit-figur">, inte en <p>."""
    ut = ['<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">']
    for st in steg:
        ut.append(f'<li><p class="facit-rubrik">{st["rubrik"]}</p>')
        for typ, x in st['rader']:
            if typ == 'm':
                ut.append(f'<div class="facit-matte">\\[{x}\\]</div>')
            elif typ == 'f':
                ut.append(f'<div class="facit-figur">{x}</div>')
            else:
                ut.append(f'<p>{x}</p>')
        ut.append('</li>')
    ut.append(f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')
    return ''.join(ut)


class Flera(_Flera):
    """Flera svarsfält. Sedan 2026-12-05 får fält med enhet svarEnhet, så att t.ex. ”90 °C” godkänns."""

    def falt(self):
        d = super().falt()
        enh = [getattr(s, 'enhet', None) for s in self.svar]
        if any(enh):
            d['svarEnhet'] = enh
        return d


class Grad(Num):
    def falt(self):
        d = super().falt()
        d['svarFormat'] = 'grader'
        return d


class Antal(Num):
    """Ett antal i en fysikuppgift: rättas exakt, utan svarVardesiffror."""
    exakt = True

    def __init__(self, v, enhet=None):
        super().__init__(v, enhet, 0)


class Mangd(Flera):
    """Flera svar i valfri ordning, t.ex. två möjliga vinklar."""

    def falt(self):
        d = super().falt()
        d['svarsstruktur'] = 'mängd'
        return d


def U(typ, familj, t, svar, steg, svartext, ledtrad, tn, fig=None, raknare=True, formaga=('procedur',), kg=None,
      niva='E', poang='1/0/0', kontroll=None, geogebra=False, arbetsinsats=None):
    return dict(typ=typ, familj=familj, t=t, svar=svar, steg=steg, svartext=svartext, ledtrad=ledtrad, tn=tn,
                fig=fig, raknare=raknare, formaga=list(formaga), kg=kg, niva=niva, poang=poang, kontroll=kontroll,
                geogebra=geogebra, arbetsinsats=arbetsinsats)


def nara(a, b, tol=1e-6):
    assert abs(a - b) <= tol, (a, b)
    return True


def sind(v):
    return math.sin(math.radians(v))


def cosd(v):
    return math.cos(math.radians(v))


def asind(x):
    return math.degrees(math.asin(x))
