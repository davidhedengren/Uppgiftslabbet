"""Hjälpfunktioner för lärarens repetitionsblad i algebra (Ma1a, VVS & ventilation), 2026-12-01.

Varje uppgift skrivs för hand i bladfilerna: text, facitsteg med egna rubriker, svar, ledtråd och nivå.
Här finns bara HTML-byggandet, svarstyperna och sympy-kontrollerna.
"""
from fractions import Fraction

import sympy
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application, parse_expr,
                                        standard_transformations)

TR = standard_transformations + (implicit_multiplication_application, convert_xor)
F = Fraction


def sp(s):
    return sympy.nsimplify(parse_expr(s.replace('·', '*').replace('−', '-'), transformations=TR,
                                      local_dict={c: sympy.Symbol(c) for c in 'EISNQOC'}), rational=True)


# ------------------------------------------------------------------ facit
def M(tex):
    return ('m', tex)


def P(html):
    return ('p', html)


def S(rubrik, *rader):
    return {'rubrik': rubrik, 'rader': rader}


def facit_html(steg, svar):
    ut = ['<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">']
    for st in steg:
        ut.append(f'<li><p class="facit-rubrik">{st["rubrik"]}</p>')
        for typ, x in st['rader']:
            ut.append(f'<div class="facit-matte">\\[{x}\\]</div>' if typ == 'm' else f'<p>{x}</p>')
        ut.append('</li>')
    ut.append(f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')
    return ''.join(ut)


# ------------------------------------------------------------------ svar
class Svar:
    sjalv = True


class Num(Svar):
    def __init__(self, v, enhet=None, tol=1e-9):
        self.v, self.enhet, self.tol = v, enhet, tol

    def falt(self):
        v = self.v
        if isinstance(v, Fraction):
            v = v.numerator if v.denominator == 1 else float(v)
        d = {'svarstyp': 'numeriskt', 'svarFormat': 'numeriskt', 'rättSvar': v, 'tolerans': self.tol}
        if self.enhet:
            d['svarEnhet'] = self.enhet
        return d


class Poly(Svar):
    def __init__(self, s, enhet=None):
        self.s, self.enhet = s, enhet

    def falt(self):
        d = {'svarstyp': 'uttryck', 'svarFormat': 'förenklat_polynom', 'rättSvar': self.s, 'tolerans': 1e-9}
        if self.enhet:
            d['svarEnhet'] = self.enhet
        return d


class Expr(Svar):
    def __init__(self, s, enhet=None):
        self.s, self.enhet = s, enhet

    def falt(self):
        d = {'svarstyp': 'uttryck', 'svarFormat': 'uttryck', 'rättSvar': self.s, 'tolerans': None}
        if self.enhet:
            d['svarEnhet'] = self.enhet
        return d


class Fakt(Svar):
    def __init__(self, s):
        self.s = s

    def falt(self):
        return {'svarstyp': 'uttryck', 'svarFormat': 'största_faktor', 'rättSvar': self.s, 'tolerans': 1e-9}


class Alt(Svar):
    """[(text, rätt, kommentar)] – rätta alternativ behöver också en kommentar som förklarar varför."""

    def __init__(self, alt):
        self.alt = alt

    def falt(self):
        a = [{'txt': t, 'ratt': r, 'kommentar': k} for t, r, k in self.alt]
        ratt = [x['txt'] for x in a if x['ratt']]
        return {'svarstyp': 'alternativ', 'svarFormat': None, 'rättSvar': None if len(ratt) != 1 else ratt[0],
                'tolerans': None, 'alternativ': a, 'visaAlternativ': True}


class Flera(Svar):
    """Flera svarsfält på samma kort, t.ex. bredd och längd."""

    def __init__(self, svar, etiketter):
        self.svar, self.etiketter = svar, etiketter

    def falt(self):
        f = [s.falt() for s in self.svar]
        d = {'svarstyp': 'flera_delar', 'svarFormat': [x['svarFormat'] for x in f],
             'rättSvar': [x['rättSvar'] for x in f], 'tolerans': [x['tolerans'] for x in f],
             'självrättning': [True] * len(f), 'svarsstruktur': 'ordnad', 'svarEtiketter': self.etiketter}
        return d


class Man(Svar):
    """Öppen fråga som rättas av läraren."""
    sjalv = False

    def falt(self):
        return {'svarstyp': 'resonemang', 'svarFormat': None, 'rättSvar': None, 'tolerans': None}


# ------------------------------------------------------------------ uppgifter
def D(etikett, fraga, svar, steg, svartext, ledtrad, tn, poang='1/0/0', niva=None, kontroll=None, kg=None,
      kgfraga=None):
    """En deluppgift. kgfraga: annan fråga på elevkortet (t.ex. när kortet har klickbara alternativ)."""
    return dict(etikett=etikett, fraga=fraga, svar=svar, steg=steg, svartext=svartext, ledtrad=ledtrad, tn=tn,
                poang=poang, niva=niva, kontroll=kontroll, kg=kg, kgfraga=kgfraga)


def U(kalla, omr, familj, niva, poang, t, svar=None, steg=None, svartext=None, ledtrad=None, tn=None, raknare=False,
      formaga=('procedur',), kg=None, kontroll=None, delar=None, intro=None, fig=None, arbetsinsats=None, typ=None):
    return dict(kalla=kalla, omr=omr, familj=familj, niva=niva, poang=poang, t=t, svar=svar, steg=steg,
                svartext=svartext, ledtrad=ledtrad, tn=tn, raknare=raknare, formaga=list(formaga), kg=kg,
                kontroll=kontroll, delar=delar, intro=intro, fig=fig, arbetsinsats=arbetsinsats, typ=typ)


# ------------------------------------------------------------------ kontroller
def KE(orig, svar):
    """Uttrycken är identiska."""
    return ('E', orig, svar)


def KQ(ekv, svar, var='x'):
    """Ekvationens lösningsmängd är {svar} (svar=None: ingen lösning)."""
    return ('Q', ekv, svar, var)


def KV(uttr, subs, svar):
    """Uttrycket har värdet svar när subs sätts in."""
    return ('V', uttr, subs, svar)


def kontrollera(k, namn):
    if k is None:
        return
    if isinstance(k, list):
        for x in k:
            kontrollera(x, namn)
        return
    if k[0] == 'E':
        d = sympy.simplify(sp(k[1]) - sp(k[2]))
        assert d == 0, (namn, k, d)
    elif k[0] == 'Q':
        v = sympy.Symbol(k[3])
        vl, hl = k[1].split('=')
        los = sympy.solveset(sp(vl) - sp(hl), v, domain=sympy.S.Reals)
        vant = sympy.EmptySet if k[2] is None else sympy.FiniteSet(sympy.nsimplify(k[2]))
        assert los == vant, (namn, k, los)
    elif k[0] == 'V':
        subs = {sympy.Symbol(a): sympy.nsimplify(b) for a, b in k[2].items()}
        val = sp(k[1]).subs(subs)
        assert sympy.simplify(val - sympy.nsimplify(k[3])) == 0, (namn, k, val)
    else:
        raise ValueError(k)
