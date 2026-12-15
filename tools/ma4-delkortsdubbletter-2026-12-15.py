"""Ma4 (uppgiftermato2.js): delkort som är identiska med ett delkort i en annan uppgift (samma spelIntro och fråga)
får ny vinkel, koefficient eller nya tal (2026-12-15, agent/DUBBLETTER_2026-12-15.md).

Den första förekomsten i banken är orörd. I kopian ändras uttrycket i uppgiftstexten t, delkortets fråga, rättSvar
för delen, delkortets facit (enligt FACITMALL) och motsvarande rader i huvudfacit. Id, nivå, poäng och flaggor
behålls. Idempotent: en del vars fråga redan är bytt hoppas över. Kör med --skriv för att spara."""
import copy
import json
import math
import re
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROT / 'tools'))
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location('dub', ROT / 'tools' / 'dubbletter-2026-12-15.py')
_dub = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_dub)
ersatt = _dub.ersatt


def li(rubrik, *delar):
    return '<li><p class="facit-rubrik">' + rubrik + '</p>' + ''.join(delar) + '</li>'


def mt(x):
    return '<div class="facit-matte">\\[' + x + '\\]</div>'


def p(x):
    return '<p>' + x + '</p>'


def facit(steg, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steg)
            + '</ol><p class="facit-svar"><strong>Svar:</strong> ' + svar + '</p></div>')


S2 = r'\frac{\sqrt2}{2}'
S3 = r'\frac{\sqrt3}{2}'
PERIOD = r'Tangens har perioden \(180^\circ\): \(\tan(v+180^\circ)=\tan v\)'

# (id, etikett): (gammalt uttryck, nytt uttryck, nytt rättSvar, nytt delkortsfacit, ändringar i huvudfacit, svarFormat)
# Huvudfacit: 'del' = delkortets facit står ordagrant i huvudfacit och byts mot det nya; annars en lista (gammalt, nytt).
D = {}

# --- Additionsformler -------------------------------------------------------------------------------------
D['1.39', 'a'] = (r'\(\cos75^\circ\)', r'\(\cos165^\circ\)', '-(sqrt(6)+sqrt(2))/4', facit([
    li(r'Skriv \(165^\circ=120^\circ+45^\circ\)', p('Cosinus för en summa av två vinklar med kända exakta värden.')),
    li(r'Additionsformeln: \(\cos(u+v)=\cos u\cos v-\sin u\sin v\)',
       mt(r'\cos165^\circ=\cos120^\circ\cos45^\circ-\sin120^\circ\sin45^\circ')),
    li('Sätt in de exakta värdena',
       mt(r'-\frac12\cdot' + S2 + r'-' + S3 + r'\cdot' + S2 + r'=-\frac{\sqrt2}{4}-\frac{\sqrt6}{4}=-\frac{\sqrt6+\sqrt2}{4}'))],
    r'\(-\frac{\sqrt6+\sqrt2}{4}\)'), 'del', None)
D['1.39', 'b'] = (r'\(\sin15^\circ\)', r'\(\sin195^\circ\)', '(sqrt(2)-sqrt(6))/4', facit([
    li(r'Skriv \(195^\circ=150^\circ+45^\circ\)', p('Sinus för en summa av två vinklar med kända exakta värden.')),
    li(r'Additionsformeln: \(\sin(u+v)=\sin u\cos v+\cos u\sin v\)',
       mt(r'\sin195^\circ=\sin150^\circ\cos45^\circ+\cos150^\circ\sin45^\circ')),
    li('Sätt in de exakta värdena',
       mt(r'\frac12\cdot' + S2 + r'-' + S3 + r'\cdot' + S2 + r'=\frac{\sqrt2}{4}-\frac{\sqrt6}{4}=\frac{\sqrt2-\sqrt6}{4}'))],
    r'\(\frac{\sqrt2-\sqrt6}{4}\)'), 'del', None)
D['1.39', 'd'] = (r'\(\cos15^\circ\)', r'\(\cos285^\circ\)', '(sqrt(6)-sqrt(2))/4', facit([
    li(r'Skriv \(285^\circ=240^\circ+45^\circ\)', p('Cosinus för en summa av två vinklar med kända exakta värden.')),
    li(r'Additionsformeln: \(\cos(u+v)=\cos u\cos v-\sin u\sin v\)',
       mt(r'\cos285^\circ=\cos240^\circ\cos45^\circ-\sin240^\circ\sin45^\circ')),
    li('Sätt in de exakta värdena',
       mt(r'-\frac12\cdot' + S2 + r'-\left(-' + S3 + r'\right)\cdot' + S2 + r'=-\frac{\sqrt2}{4}+\frac{\sqrt6}{4}=\frac{\sqrt6-\sqrt2}{4}'))],
    r'\(\frac{\sqrt6-\sqrt2}{4}\)'), 'del', None)
D['1.49', 'a'] = (r'\(\sin75^\circ\)', r'\(\sin165^\circ\)', '\\frac{\\sqrt6-\\sqrt2}{4}', facit([
    li(r'\(165^\circ=120^\circ+45^\circ\) och sinus av en summa', p(r'\(\sin(u+v)=\sin u\cos v+\cos u\sin v\)')),
    li('Sätt in de exakta värdena',
       mt(r'\sin165^\circ=' + S3 + r'\cdot' + S2 + r'+\left(-\frac12\right)\cdot' + S2 + r'=\frac{\sqrt6-\sqrt2}{4}'))],
    r'\(\frac{\sqrt6-\sqrt2}{4}\)'), 'del', None)
D['1.49', 'c'] = (r'\(\sin15^\circ\)', r'\(\cos195^\circ\)', '-\\frac{\\sqrt6+\\sqrt2}{4}', facit([
    li(r'\(195^\circ=150^\circ+45^\circ\) och cosinus av en summa', p(r'\(\cos(u+v)=\cos u\cos v-\sin u\sin v\)')),
    li('Sätt in de exakta värdena',
       mt(r'\cos195^\circ=-' + S3 + r'\cdot' + S2 + r'-\frac12\cdot' + S2 + r'=-\frac{\sqrt6+\sqrt2}{4}'))],
    r'\(-\frac{\sqrt6+\sqrt2}{4}\)'), 'del', None)

# --- a sin x + b cos x ------------------------------------------------------------------------------------
D['1.131', 'a'] = (r'\(3\sin x+4\cos x\)', r'\(4\sin x+3\cos x\)', [5.0, math.degrees(math.atan2(3, 4))], facit([
    li(r'Jämför koefficienter: \(R\sin(x+v)=R\cos v\,\sin x+R\sin v\,\cos x\)', mt(r'R\cos v=4,\qquad R\sin v=3')),
    li(r'Kvadrera och addera, trigonometriska ettan: \(R=\sqrt{a^2+b^2}\)', mt(r'R=\sqrt{4^2+3^2}=5')),
    li(r'Dela ekvationerna: \(\tan v=\dfrac{R\sin v}{R\cos v}\)', mt(r'\tan v=\frac34\ \Rightarrow\ v\approx36{,}9^\circ')),
    li(r'Rätt kvadrant för \(v\)', p(r'Båda koefficienterna är positiva, så \(v\) ligger i första kvadranten.'))],
    r'\(R=5\), \(v\approx36{,}9^\circ\)'), 'del', None)

# --- Derivator --------------------------------------------------------------------------------------------
D['2.255', 'b'] = (r'\(\ln(x^2+1)\)', r'\(\ln(x^2+3)\)', '2x/(x^2+3)', facit([
    li(r"Kedjeregeln: \(D\ln u=\dfrac{u'}{u}\) med \(u=x^2+3\)", mt(r"u'=2x\quad\Rightarrow\quad D\ln(x^2+3)=\frac{2x}{x^2+3}"))],
    r'\(\frac{2x}{x^2+3}\)'),
    [(r'D\ln(x^2+1)=\frac{2x}{x^2+1}', r'D\ln(x^2+3)=\frac{2x}{x^2+3}'),
     (r'b) \(\frac{2x}{x^2+1}\)', r'b) \(\frac{2x}{x^2+3}\)')], None)
D['2.255', 'c'] = (r'\(\sin(5x)\)', r'\(\sin(6x)\)', '6*cos(6x)', facit([
    li(r'Derivatan av \(\sin kx\) är \(k\cos kx\)', p(r'Här är \(k=6\).'), mt(r'D\sin6x=6\cos6x'))],
    r'\(6\cos6x\)'),
    [(r'D\sin5x=5\cos5x', r'D\sin6x=6\cos6x'), (r'c) \(5\cos5x\)', r'c) \(6\cos6x\)')], None)
D['2.56', 'b'] = (r'\(\cos(4x)\)', r'\(\cos(7x)\)', '-7\\sin7x', facit([
    li(r'Derivatan av \(\cos kx\) är \(-k\sin kx\)', p(r'Här är \(k=7\).'), mt(r'D\cos7x=-7\sin7x'))],
    r'\(-7\sin7x\)'), [(r'<strong>\(-4\sin4x\)</strong>', r'<strong>\(-7\sin7x\)</strong>')], None)
D['2.151', 'a'] = (r'\(4\sin x\)', r'\(6\sin x\)', '6\\cos x', facit([
    li(r"Derivatan av sinus: \((\sin x)'=\cos x\)", p('Konstanten 6 står kvar som faktor.'), mt(r'D(6\sin x)=6\cos x'))],
    r'\(6\cos x\)'), [(r'\(\boxed{4\cos x}\)', r'\(\boxed{6\cos x}\)')], None)
D['2.151', 'b'] = (r'\(7\cos x\)', r'\(8\cos x\)', '-8\\sin x', facit([
    li(r"Derivatan av cosinus: \((\cos x)'=-\sin x\)", p('Konstanten 8 står kvar som faktor.'),
       mt(r'D(8\cos x)=8\cdot(-\sin x)=-8\sin x'))],
    r'\(-8\sin x\)'), [(r'\(\boxed{-7\sin x}\)', r'\(\boxed{-8\sin x}\)')], None)
D['2.151', 'd'] = (r'\(2\sin x-5\cos x\)', r'\(5\sin x-2\cos x\)', '5\\cos x+2\\sin x', facit([
    li(r"Derivera term för term: \((\sin x)'=\cos x\) och \((\cos x)'=-\sin x\)",
       mt(r'D(5\sin x-2\cos x)=5\cos x-2(-\sin x)=5\cos x+2\sin x'))],
    r'\(5\cos x+2\sin x\)'),
    [(r'\[2\cos x-5(-\sin x)=\boxed{2\cos x+5\sin x}\]', r'\[5\cos x-2(-\sin x)=\boxed{5\cos x+2\sin x}\]')], None)
D['2.10', 'c'] = (r'\(h(x)=\ln(4x)\)', r'\(h(x)=\ln(7x)\)', '1/x', facit([
    li(r'Logaritmlagen: \(\ln(ab)=\ln a+\ln b\)', mt(r'h(x)=\ln(7x)=\ln7+\ln x')),
    li(r'Derivatan av \(\ln x\) är \(\frac1x\), och konstanten \(\ln7\) har derivatan 0', mt(r"h'(x)=\frac1x"))],
    r"\(h'(x)=\frac1x\)"), [], None)
D['2.113', 'a'] = (r'\(\ln x\)', r'\(3\ln x\)', '3/x', facit([
    li(r"Derivatan av \(\ln x\): \((\ln x)'=\frac1x\)", p('Konstanten 3 står kvar som faktor.'),
       mt(r'D(3\ln x)=3\cdot\frac1x=\frac3x'))],
    r'\(\frac3x\)'), [(r"\[(\ln x)'=\boxed{1/x}\]", r"\[(3\ln x)'=3\cdot\frac1x=\boxed{3/x}\]")], None)
D['2.13', 'c'] = (r'\(e^{x^2}\)', r'\(e^{2x^2}\)', '4x*e^(2x^2)', facit([
    li(r"Kedjeregeln: \(De^{u}=u'e^{u}\) med \(u=2x^2\)", mt(r"u'=4x\quad\Rightarrow\quad De^{2x^2}=4xe^{2x^2}"))],
    r'\(4xe^{2x^2}\)'), [(r'<strong>\(2xe^{x^2}\)</strong>', r'<strong>\(4xe^{2x^2}\)</strong>')], None)
D['2.13', 'd'] = (r'\(e^{\sin x}\)', r'\(e^{\cos x}\)', '-sin(x)*e^(cos(x))', facit([
    li(r"Kedjeregeln: \(De^{u}=u'e^{u}\) med \(u=\cos x\)",
       mt(r"u'=-\sin x\quad\Rightarrow\quad De^{\cos x}=-\sin x\,e^{\cos x}"))],
    r'\(-\sin x\,e^{\cos x}\)'), [(r'<strong>\(e^{\sin x}\cos x\)</strong>', r'<strong>\(-\sin x\,e^{\cos x}\)</strong>')], None)
D['2.142', 'b'] = (r'\(\ln x=2\)', r'\(\ln x=3\)', 'x=e^3', facit([
    li(r'Definitionen av \(\ln\): \(\ln x=a\) betyder \(x=e^a\)', mt(r'\ln x=3\quad\Rightarrow\quad x=e^3'))],
    r'\(x=e^3\)'), [(r'<strong>\(x=e^2\)</strong>', r'<strong>\(x=e^3\)</strong>')], None)
D['2.142', 'c'] = (r'\(\ln(x-1)=\ln5\)', r'\(\ln(x+2)=\ln7\)', 'x=5', facit([
    li(r'Samma logaritm i båda leden: \(\ln a=\ln b\) betyder \(a=b\)', mt(r'x+2=7\quad\Rightarrow\quad x=5')),
    li('Kontrollera att logaritmen är definierad', p(r'\(x+2=7&gt;0\), så lösningen gäller.'))],
    r'\(x=5\)'), [(r'<strong>\(x=6\)</strong>', r'<strong>\(x=5\)</strong>')], None)
D['2.235', 'd'] = (r'\(p(x)=2^x\)', r'\(p(x)=5^x\)', '5^x*ln(5)', facit([
    li(r'Derivatan av en exponentialfunktion: \(D\,a^x=a^x\ln a\)', mt(r"p'(x)=5^x\ln5"))],
    r"\(p'(x)=5^x\ln5\)"), [(r'<strong>\(2^x\ln2\)</strong>', r'<strong>\(5^x\ln5\)</strong>')], None)

# --- Dubbla vinkeln och trigonometriska ettan ---------------------------------------------------------------
D['1.147', 'a'] = (r'\(2\sin x\cos x\)', r'\(6\sin x\cos x\)', '3*sin(2x)', facit([
    li(r'Dubbla vinkeln för sinus: \(\sin2x=2\sin x\cos x\)',
       p(r'Skriv 6 som \(3\cdot2\), så att produkten \(2\sin x\cos x\) syns.'),
       mt(r'6\sin x\cos x=3\cdot2\sin x\cos x=3\sin2x'))],
    r'\(3\sin2x\)'), 'del', None)
D['1.147', 'b'] = (r'\(2\cos^2x-1\)', r'\(4\cos^2x-2\)', '2*cos(2x)', facit([
    li(r'Cosinusformen \(\cos2x=2\cos^2x-1\)', p(r'Bryt ut 2, så att uttrycket \(2\cos^2x-1\) syns.'),
       mt(r'4\cos^2x-2=2(2\cos^2x-1)=2\cos2x'))],
    r'\(2\cos2x\)'), 'del', None)
D['1.147', 'c'] = (r'\(1-2\sin^2x\)', r'\(5-10\sin^2x\)', '5*cos(2x)', facit([
    li(r'Cosinusformen \(\cos2x=1-2\sin^2x\)', p(r'Bryt ut 5, så att uttrycket \(1-2\sin^2x\) syns.'),
       mt(r'5-10\sin^2x=5(1-2\sin^2x)=5\cos2x'))],
    r'\(5\cos2x\)'), 'del', None)
D['1.302', 'a'] = (r'\(1-\sin^2x\)', r'\(3-3\sin^2x\)', '3*cos(x)^2', facit([
    li(r'Trigonometriska ettan: \(\sin^2x+\cos^2x=1\)', p(r'Det ger \(1-\sin^2x=\cos^2x\). Bryt först ut 3.'),
       mt(r'3-3\sin^2x=3(1-\sin^2x)=3\cos^2x'))],
    r'\(3\cos^2x\)'), 'del', None)
D['1.302', 'b'] = (r'\(1-\cos^2x\)', r'\(2-2\cos^2x\)', '2*sin(x)^2', facit([
    li(r'Trigonometriska ettan: \(\sin^2x+\cos^2x=1\)', p(r'Det ger \(1-\cos^2x=\sin^2x\). Bryt först ut 2.'),
       mt(r'2-2\cos^2x=2(1-\cos^2x)=2\sin^2x'))],
    r'\(2\sin^2x\)'), 'del', None)
D['1.142', 'b'] = (r'\(1-\cos^2x\)', r'\(\cos^2x-1\)', '-sin(x)^2', facit([
    li(r'Trigonometriska ettan: \(\sin^2x+\cos^2x=1\)', p(r'Det ger \(\cos^2x=1-\sin^2x\).'),
       mt(r'\cos^2x-1=(1-\sin^2x)-1=-\sin^2x'))],
    r'\(-\sin^2x\)'), 'del', None)

# --- Exakta värden i enhetscirkeln ------------------------------------------------------------------------
D['1.08', 'a'] = (r'\(\sin 30^\circ\)', r'\(\cos 60^\circ\)', '1/2', facit([
    li(r'Cosinus är x-koordinaten: \(\cos v=x\)', p(r'\(60^\circ\) ligger i första kvadranten, så värdet är positivt.')),
    li(r'Standardvärdet för \(60^\circ\)', mt(r'\cos60^\circ=\frac12'))],
    r'\(\frac12\)'), 'del', None)
D['1.08', 'b'] = (r'\(\cos 120^\circ\)', r'\(\sin 135^\circ\)', '(sqrt(2))/(2)', facit([
    li(r'\(135^\circ=180^\circ-45^\circ\) ligger i andra kvadranten',
       p('I andra kvadranten är y-koordinaten, alltså sinus, positiv.')),
    li(r'Referensvinkeln \(45^\circ\): \(\sin45^\circ=\tfrac{\sqrt2}{2}\)', mt(r'\sin135^\circ=\sin45^\circ=' + S2))],
    r'\(' + S2 + r'\)'), 'del', None)
D['1.12', 'b'] = (r'\(\sin 225^\circ\)', r'\(\cos 315^\circ\)', '(sqrt(2))/(2)', facit([
    li(r'\(315^\circ=360^\circ-45^\circ\) ligger i fjärde kvadranten', p('Där är cosinus (x-koordinaten) positiv.')),
    li(r'Referensvinkeln \(45^\circ\): \(\cos45^\circ=\tfrac{\sqrt2}{2}\)', mt(r'\cos315^\circ=\cos45^\circ=' + S2))],
    r'\(' + S2 + r'\)'), 'del', None)
D['1.140', 'a'] = (r'\(\sin 30^\circ\)', r'\(\sin 60^\circ\)', '(sqrt(3))/(2)', facit([
    li(r'\(60^\circ\) ligger i första kvadranten', p('Där är sinus positiv.')),
    li('Standardvärdet för sinus', mt(r'\sin60^\circ=' + S3))],
    r'\(' + S3 + r'\)'), 'del', None)
D['1.140', 'b'] = (r'\(\cos 150^\circ\)', r'\(\cos 135^\circ\)', '-(sqrt(2))/(2)', facit([
    li(r'\(135^\circ=180^\circ-45^\circ\) ligger i andra kvadranten', p('Där är cosinus negativ.')),
    li(r'Referensvinkeln \(45^\circ\): \(\cos45^\circ=\tfrac{\sqrt2}{2}\)', mt(r'\cos135^\circ=-\cos45^\circ=-' + S2))],
    r'\(-' + S2 + r'\)'), 'del', None)
D['1.140', 'c'] = (r'\(\tan 225^\circ\)', r'\(\tan 240^\circ\)', 'sqrt(3)', facit([
    li(PERIOD, mt(r'\tan240^\circ=\tan(60^\circ+180^\circ)=\tan60^\circ')),
    li(r'Standardvärdet \(\tan60^\circ=\sqrt3\)',
       p(r'\(\tan60^\circ=\dfrac{\sin60^\circ}{\cos60^\circ}=\dfrac{\sqrt3/2}{1/2}=\sqrt3\)'))],
    r'\(\sqrt3\)'), 'del', 'uttryck')
D['1.323', 'b'] = (r'\(\cos(210^\circ)\)', r'\(\sin(120^\circ)\)', 'sqrt(3)/2', facit([
    li(r'\(120^\circ=180^\circ-60^\circ\), andra kvadranten', p('Sinus (y-koordinaten) är positiv där.')),
    li(r'Referensvinkeln \(60^\circ\): \(\sin60^\circ=\tfrac{\sqrt3}{2}\)', mt(r'\sin120^\circ=\sin60^\circ=' + S3))],
    r'\(' + S3 + r'\)'), 'del', None)
D['1.95', 'a'] = (r'\(\sin 30^\circ\)', r'\(\cos 30^\circ\)', 'sqrt(3)/2', facit([
    li(r'\(30^\circ\) är en standardvinkel i första kvadranten', p('Där är alla trigonometriska värden positiva.')),
    li(r'Cosinus är x-koordinaten: \(\cos30^\circ=\tfrac{\sqrt3}{2}\)', mt(r'\cos30^\circ=' + S3))],
    r'\(' + S3 + r'\)'), 'del', None)
D['1.95', 'b'] = (r'\(\cos 120^\circ\)', r'\(\cos(-120^\circ)\)', '-1/2', facit([
    li(r'Cosinus är samma för \(v\) och \(-v\): \(\cos(-v)=\cos v\)',
       p(r'Vinklarna \(-120^\circ\) och \(120^\circ\) ger punkter som är spegelbilder i x-axeln, så de har samma '
         r'x-koordinat.'), mt(r'\cos(-120^\circ)=\cos120^\circ')),
    li(r'\(120^\circ\) ligger i andra kvadranten med referensvinkeln \(60^\circ\)',
       mt(r'\cos120^\circ=-\cos60^\circ=-\frac12'))],
    r'\(-\frac12\)'), 'del', None)
D['1.95', 'c'] = (r'\(\tan 225^\circ\)', r'\(\tan 210^\circ\)', 'sqrt(3)/3', facit([
    li(PERIOD, mt(r'\tan210^\circ=\tan(30^\circ+180^\circ)=\tan30^\circ')),
    li(r'Standardvärdet \(\tan30^\circ=\tfrac{1}{\sqrt3}\)',
       p(r'\(\tan30^\circ=\dfrac{\sin30^\circ}{\cos30^\circ}=\dfrac{1/2}{\sqrt3/2}=\dfrac{1}{\sqrt3}=\dfrac{\sqrt3}{3}\)'))],
    r'\(\frac{\sqrt3}{3}\)'), 'del', 'uttryck')

# --- Radianer och trigonometriska grundekvationer --------------------------------------------------------
D['1.286', 'a'] = (r'\(210^\circ\)', r'\(240^\circ\)', '4*pi/3', facit([
    li(r'Omvandling: \(180^\circ=\pi\) rad, alltså \(1^\circ=\frac{\pi}{180}\) rad',
       mt(r'240^\circ=240\cdot\frac{\pi}{180}=\frac{4\pi}{3}'))],
    r'\(\frac{4\pi}{3}\)'), [(r'\(210\pi/180=\)<strong>\(7\pi/6\)</strong>', r'\(240\pi/180=\)<strong>\(4\pi/3\)</strong>')], None)
D['1.122', 'b'] = (r'\(\sin x=-1\)', r'\(\sin x=1\)', 'x=90', facit([
    li(r'Sinus är y-koordinaten, och \(y=1\) bara högst upp på enhetscirkeln', p(r'Punkten \((0,1)\).')),
    li('Ett kvarts varv', mt(r'x=90^\circ'))],
    r'\(x=90^\circ\)'), 'del', None)
D['1.326', 'd'] = (r'\(\sin x=-1\)', r'\(3\sin x=-3\)', 'x=270', facit([
    li('Dela båda leden med 3', mt(r'\sin x=-1')),
    li(r'Sinus är y-koordinaten, och \(y=-1\) bara längst ned på enhetscirkeln',
       p(r'Punkten \((0,-1)\) nås efter tre kvarts varv.'), mt(r'x=270^\circ'))],
    r'\(x=270^\circ\)'), 'del', None)
D['1.71', 'c'] = (r'\(\tan x=1\)', r'\(\tan x=-\sqrt3\)', ['120', '300'], facit([
    li(r'Grundlösning: \(\tan60^\circ=\sqrt3\)',
       p(r'Tangens är negativ i andra och fjärde kvadranten. Referensvinkeln är \(60^\circ\).'),
       mt(r'x=180^\circ-60^\circ=120^\circ')),
    li(r'Tangens har perioden \(180^\circ\): \(\tan(x+180^\circ)=\tan x\)',
       mt(r'x=120^\circ,\quad x=120^\circ+180^\circ=300^\circ'))],
    r'\(x=120^\circ\) eller \(x=300^\circ\)'), 'del', None)
D['1.92', 'c'] = (r'\(\tan x=\sqrt3\)', r'\(\tan x=\frac{\sqrt3}{3}\)', [30, 210], facit([
    li(r'Grundlösning: \(\tan30^\circ=\frac{\sqrt3}{3}\)', p('Tangens positiv: första och tredje kvadranten.')),
    li(r'Tangens har perioden \(180^\circ\): \(\tan(x+180^\circ)=\tan x\)',
       mt(r'x=30^\circ,\quad x=30^\circ+180^\circ=210^\circ'))],
    r'\(x=30^\circ\) eller \(x=210^\circ\)'), 'del', None)

# --- Integraler och primitiva funktioner -------------------------------------------------------------------
POT = r'Primitiv funktion till en potens: \(x^n\) har den primitiva funktionen \(\frac{x^{n+1}}{n+1}\)'
D['3.115', 'a'] = (r'\(f(x)=6x^2-4x+3\)', r'\(f(x)=9x^2+2x-5\)', '3x^3+x^2-5x', facit([
    li(POT, mt(r'F(x)=9\cdot\frac{x^3}{3}+2\cdot\frac{x^2}{2}-5x=3x^3+x^2-5x')),
    li('Kontrollera genom att derivera', mt(r"F'(x)=9x^2+2x-5"))],
    r'\(F(x)=3x^3+x^2-5x\)'),
    [(r'<strong>\(F(x)=2x^3-2x^2+3x\)</strong>', r'<strong>\(F(x)=3x^3+x^2-5x\)</strong>')], None)
D['3.115', 'd'] = (r'\(p(x)=1/x\)', r'\(p(x)=7/x\)', '7\\ln x', facit([
    li(r'En primitiv funktion till \(\frac1x\) är \(\ln x\) för \(x&gt;0\)', p('Konstanten 7 står kvar som faktor.'),
       mt(r'P(x)=7\ln x'))],
    r'\(P(x)=7\ln x\)'), [(r'<strong>\(P(x)=\ln x\)</strong>', r'<strong>\(P(x)=7\ln x\)</strong>')], None)
D['3.82', 'a'] = (r'\(f(x)=6x^2-4x+3\)', r'\(f(x)=12x^2-6x+1\)', '4x^3-3x^2+x', facit([
    li(POT, mt(r'F(x)=12\cdot\frac{x^3}{3}-6\cdot\frac{x^2}{2}+x=4x^3-3x^2+x')),
    li('Kontrollera genom att derivera', mt(r"F'(x)=12x^2-6x+1"))],
    r'\(F(x)=4x^3-3x^2+x\)'), [(r'\(F(x)=2x^3-2x^2+3x\)', r'\(F(x)=4x^3-3x^2+x\)')], None)
INT = r'Integralens värde: \(\int_a^bf(x)\,dx=F(b)-F(a)\)'
D['3.213', 'c'] = (r'\(\int_0^{\pi}\sin x\,dx\)', r'\(\int_0^{\pi}3\sin x\,dx\)', 6, facit([
    li(r'En primitiv funktion till \(3\sin x\) är \(-3\cos x\)', mt(r'\int_0^{\pi}3\sin x\,dx=\Big[-3\cos x\Big]_0^{\pi}')),
    li(INT, mt(r'-3\cos\pi-(-3\cos0)=3+3=6'))],
    '6'), [(r'\([-\cos x]_0^\pi=1-(-1)=\)<strong>2</strong>', r'\([-3\cos x]_0^\pi=3-(-3)=\)<strong>6</strong>')], None)
D['3.226', 'a'] = (r'\(\int_0^3 2x\,dx\)', r'\(\int_0^4 2x\,dx\)', 16, facit([
    li(r'Primitiv funktion till en potens: \(\int x^n\,dx=\frac{x^{n+1}}{n+1}+C\)',
       mt(r'\int_0^4 2x\,dx=\Big[x^2\Big]_0^4=16-0=16'))],
    '16'), [(r'\[\Big[x^2\Big]_0^3=9\]', r'\[\Big[x^2\Big]_0^4=16\]'),
            (r'a) 9 b) 0 c) 1 d) 2', r'a) 16 b) 0 c) 1 d) 2')], None)
D['3.226', 'd'] = (r'\(\int_0^{\pi/2}2\sin x\,dx\)', r'\(\int_0^{\pi/2}4\sin x\,dx\)', 4, facit([
    li(r'En primitiv funktion till \(4\sin x\) är \(-4\cos x\)',
       mt(r'\Big[-4\cos x\Big]_0^{\pi/2}=-4\cos\frac\pi2+4\cos0=0+4=4'))],
    '4'), [(r'd) En primitiv funktion till \(2\sin x\) är \(-2\cos x\)', r'd) En primitiv funktion till \(4\sin x\) är \(-4\cos x\)'),
           (r'\[\Big[-2\cos x\Big]_0^{\pi/2}=0+2=2\]', r'\[\Big[-4\cos x\Big]_0^{\pi/2}=0+4=4\]'),
           (r'a) 16 b) 0 c) 1 d) 2', r'a) 16 b) 0 c) 1 d) 4')], None)
D['3.34', 'a'] = (r'\(\int_0^2(3x^2+1)\,dx\)', r'\(\int_0^2(3x^2+2)\,dx\)', 12, facit([
    li(INT, p(r'En primitiv funktion till \(3x^2+2\) är \(x^3+2x\).'), mt(r'\Big[x^3+2x\Big]_0^2=(8+4)-0=12'))],
    '12'), [(r'\(\int(3x^2+1)dx=x^3+x\), så \([x^3+x]_0^2=8+2=\boxed{10}\)',
             r'\(\int(3x^2+2)dx=x^3+2x\), så \([x^3+2x]_0^2=8+4=\boxed{12}\)')], None)
D['3.47', 'd'] = (r'\(\int_0^{\pi/2}\cos x\,dx\)', r'\(\int_0^{\pi/6}\cos x\,dx\)', 0.5, facit([
    li(r'En primitiv funktion till \(\cos x\) är \(\sin x\)', mt(r'\Big[\sin x\Big]_0^{\pi/6}=\sin\frac\pi6-\sin0=\frac12'))],
    r'\(\frac12\)'), [(r'\[[\sin x]_0^{\pi/2}=1-0=\boxed{1}\]', r'\[[\sin x]_0^{\pi/6}=\frac12-0=\boxed{\frac12}\]')], None)
D['3.85', 'd'] = (r'\(\int_1^e\frac{1}{x}\,dx\)', r'\(\int_1^e\frac{3}{x}\,dx\)', 3, facit([
    li(r'En primitiv funktion till \(\frac3x\) är \(3\ln x\)', mt(r'\Big[3\ln x\Big]_1^e=3\ln e-3\ln1=3-0=3'))],
    '3'), [(r'd) \([\ln x]_1^e=\)<strong>1</strong>', r'd) \([3\ln x]_1^e=3-0=\)<strong>3</strong>')], None)
D['3.86', 'b'] = (r'\(\int_0^{\pi/2}\cos x\,dx\)', r'\(\int_0^{\pi/2}5\cos x\,dx\)', 5, facit([
    li(r'En primitiv funktion till \(5\cos x\) är \(5\sin x\)', mt(r'\Big[5\sin x\Big]_0^{\pi/2}=5-0=5'))],
    '5'), [(r'b) En primitiv funktion till \(\cos x\) är \(\sin x\)</p><div class="facit-matte">\[\Big[\sin x\Big]_0^{\pi/2}=1-0=1\]',
            r'b) En primitiv funktion till \(5\cos x\) är \(5\sin x\)</p><div class="facit-matte">\[\Big[5\sin x\Big]_0^{\pi/2}=5-0=5\]'),
           (r'a) 8 b) 1 c) 1', r'a) 8 b) 5 c) 1')], None)
D['3.86', 'c'] = (r'\(\int_1^e\frac{1}{x}\,dx\)', r'\(\int_1^{e^2}\frac{1}{x}\,dx\)', 2, facit([
    li(r'En primitiv funktion till \(\frac1x\) är \(\ln x\)', mt(r'\Big[\ln x\Big]_1^{e^2}=\ln e^2-\ln1=2-0=2'))],
    '2'), [(r'\[\Big[\ln x\Big]_1^e=1-0=1\]', r'\[\Big[\ln x\Big]_1^{e^2}=2-0=2\]'),
           (r'a) 8 b) 5 c) 1', r'a) 8 b) 5 c) 2')], None)

# --- Komplexa tal -----------------------------------------------------------------------------------------
PERI = r'Potenserna av \(i\) upprepas med perioden 4: \(i^4=1\)'
D['4.185', 'c'] = (r'\(i^{35}\)', r'\(i^{31}\)', '-i', facit([
    li(PERI, mt(r'31=4\cdot7+3')), li('Bara resten 3 påverkar', mt(r'i^{31}=(i^4)^7\cdot i^3=1\cdot i^3=-i'))],
    r'\(-i\)'), [(r'\(35=4\cdot8+3\), alltså \(i^{35}=i^3=-i\)', r'\(31=4\cdot7+3\), alltså \(i^{31}=i^3=-i\)')], None)
D['4.26', 'c'] = (r'\(i^{103}\)', r'\(i^{63}\)', '-i', facit([
    li(PERI, mt(r'63=4\cdot15+3')), li('Bara resten 3 påverkar', mt(r'i^{63}=(i^4)^{15}\cdot i^3=1\cdot i^3=-i'))],
    r'\(-i\)'), [(r'\[103=4\cdot25+3\Rightarrow i^{103}=i^3=\boxed{-i}\]', r'\[63=4\cdot15+3\Rightarrow i^{63}=i^3=\boxed{-i}\]')], None)
D['4.119', 'a'] = (r'\(\frac{3+i}{1-i}\)', r'\(\frac{1+3i}{1-i}\)', '-1+2*i', facit([
    li(r'Förläng med nämnarens konjugat \(1+i\)', mt(r'\frac{1+3i}{1-i}=\frac{(1+3i)(1+i)}{(1-i)(1+i)}')),
    li(r'Nämnaren med konjugatregeln: \((a-bi)(a+bi)=a^2+b^2\)', mt(r'(1-i)(1+i)=1+1=2')),
    li(r'Täljaren med \(i^2=-1\)', mt(r'(1+3i)(1+i)=1+i+3i+3i^2=-2+4i')),
    li('Dela realdelen och imaginärdelen med 2', mt(r'\frac{-2+4i}{2}=-1+2i'))],
    r'\(-1+2i\)'), [(r'\(\frac{(3+i)(1+i)}2=\)<strong>\(1+2i\)</strong>',
                     r'\(\frac{(1+3i)(1+i)}2=\frac{-2+4i}{2}=\)<strong>\(-1+2i\)</strong>')], None)
D['4.186', 'b'] = (r'\((4-3i)-(1+6i)\)', r'\((7-2i)-(3+6i)\)', '4-8*i', facit([
    li(r'Subtraktion: \((a+bi)-(c+di)=(a-c)+(b-d)i\)', p('Subtrahera realdelarna för sig och imaginärdelarna för sig.'), mt(r'(7-3)+(-2-6)i=4-8i'))],
    r'\(4-8i\)'), [(r'\((4-1)+(-3-6)i=\boxed{3-9i}\)', r'\((7-3)+(-2-6)i=\boxed{4-8i}\)')], None)
D['4.47', 'a'] = (r'\((2+3i)(4-i)\)', r'\((3+2i)(4-i)\)', '14+5*i', facit([
    li('Multiplicera varje term med varje term', mt(r'(3+2i)(4-i)=12-3i+8i-2i^2')),
    li(r'Använd \(i^2=-1\)', mt(r'12+5i+2=14+5i'))],
    r'\(14+5i\)'), [(r'\(8-2i+12i-3i^2=\)<strong>\(11+10i\)</strong>', r'\(12-3i+8i-2i^2=\)<strong>\(14+5i\)</strong>')], None)
D['4.47', 'b'] = (r'\((1-2i)^2\)', r'\((3-i)^2\)', '8-6*i', facit([
    li(r'Kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)', mt(r'(3-i)^2=9-6i+i^2')),
    li(r'Använd \(i^2=-1\)', mt(r'9-6i-1=8-6i'))],
    r'\(8-6i\)'), [(r'\(1-4i+4i^2=\)<strong>\(-3-4i\)</strong>', r'\(9-6i+i^2=\)<strong>\(8-6i\)</strong>')], None)
D['4.47', 'c'] = (r'\((3+i)(3-i)\)', r'\((4+i)(4-i)\)', 17, facit([
    li(r'Konjugatregeln: \((a+b)(a-b)=a^2-b^2\)', mt(r'(4+i)(4-i)=16-i^2')),
    li(r'Använd \(i^2=-1\)', mt(r'16-(-1)=17'))],
    '17'), [(r'\(9-i^2=\)<strong>10</strong>', r'\(16-i^2=\)<strong>17</strong>')], None)
D['4.61', 'a'] = (r'\(2\left(\cos(\pi/6)+i\sin(\pi/6)\right)\cdot3\left(\cos(\pi/4)+i\sin(\pi/4)\right)\)',
                  r'\(2\left(\cos(\pi/3)+i\sin(\pi/3)\right)\cdot4\left(\cos(\pi/4)+i\sin(\pi/4)\right)\)',
                  '8*(cos(7*pi/12)+i*sin(7*pi/12))', facit([
    li(r'Multiplikation: \(|z_1z_2|=|z_1|\,|z_2|\) och \(\arg(z_1z_2)=\arg z_1+\arg z_2\)',
       p('Multiplicera absolutbeloppen och addera argumenten.')),
    li('Absolutbelopp och argument', mt(r'2\cdot4=8,\qquad\frac\pi3+\frac\pi4=\frac{4\pi}{12}+\frac{3\pi}{12}=\frac{7\pi}{12}'))],
    r'\(8\left(\cos(7\pi/12)+i\sin(7\pi/12)\right)\)'),
    [(r'Multiplicera absolutbelopp och addera argument: <strong>\(6\left(\cos(5\pi/12)+i\sin(5\pi/12)\right)\)</strong>',
      r'Multiplicera absolutbeloppen, \(2\cdot4=8\), och addera argumenten, \(\frac\pi3+\frac\pi4=\frac{7\pi}{12}\): '
      r'<strong>\(8\left(\cos(7\pi/12)+i\sin(7\pi/12)\right)\)</strong>')], None)
D['4.61', 'b'] = (r'\(\frac{8\left(\cos(5\pi/6)+i\sin(5\pi/6)\right)}{2\left(\cos(\pi/3)+i\sin(\pi/3)\right)}\)',
                  r'\(\frac{10\left(\cos(7\pi/6)+i\sin(7\pi/6)\right)}{2\left(\cos(\pi/2)+i\sin(\pi/2)\right)}\)',
                  '5*(cos(2*pi/3)+i*sin(2*pi/3))', facit([
    li(r'Division: \(\left|\frac{z_1}{z_2}\right|=\frac{|z_1|}{|z_2|}\) och \(\arg\frac{z_1}{z_2}=\arg z_1-\arg z_2\)',
       p('Dividera absolutbeloppen och subtrahera argumenten.')),
    li('Absolutbelopp och argument',
       mt(r'\frac{10}{2}=5,\qquad\frac{7\pi}6-\frac\pi2=\frac{7\pi}6-\frac{3\pi}6=\frac{2\pi}3'))],
    r'\(5\left(\cos(2\pi/3)+i\sin(2\pi/3)\right)\)'),
    [(r'Dividera absolutbelopp och subtrahera argument: <strong>\(4\left(\cos(\pi/2)+i\sin(\pi/2)\right)\)</strong>',
      r'Dividera absolutbeloppen, \(10/2=5\), och subtrahera argumenten, \(\frac{7\pi}6-\frac\pi2=\frac{2\pi}3\): '
      r'<strong>\(5\left(\cos(2\pi/3)+i\sin(2\pi/3)\right)\)</strong>')], None)
D['4.55', 'd'] = (r'\(2\sqrt2\left(\cos(7\pi/4)+i\sin(7\pi/4)\right)\)', r'\(2\sqrt2\left(\cos(5\pi/4)+i\sin(5\pi/4)\right)\)',
                  '-2-2i', facit([
    li(r'Polär form: \(r(\cos v+i\sin v)=r\cos v+ir\sin v\)',
       p(r'\(\frac{5\pi}{4}\) ligger i tredje kvadranten, där både cosinus och sinus är negativa: '
         r'\(\cos\frac{5\pi}4=\sin\frac{5\pi}4=-\frac{\sqrt2}{2}\).')),
    li('Multiplicera in absolutbeloppet', mt(r'2\sqrt2\left(-\frac{\sqrt2}{2}-\frac{\sqrt2}{2}i\right)=-2-2i'))],
    r'\(-2-2i\)'), [(r'\[2\sqrt2(\sqrt2/2-i\sqrt2/2)=\boxed{2-2i}\]', r'\[2\sqrt2(-\sqrt2/2-i\sqrt2/2)=\boxed{-2-2i}\]')], None)

# --- Polynomdivision ---------------------------------------------------------------------------------------
def pdiv(steg, kontroll, svar):
    rader = [li(r'Nästa term i kvoten är \(' + term + r'\)', mt(r + r'\quad\Rightarrow\quad\text{kvar: }' + kvar))
             for term, r, kvar in steg]
    return facit(rader + [li('Kontrollera genom att multiplicera', mt(kontroll))], svar)


D['4.165', 'b'] = (r'\(\frac{x^3-8}{x-2}\)', r'\(\frac{x^3-27}{x-3}\)', 'x^2+3x+9', pdiv([
    ('x^2', r'x^2(x-3)=x^3-3x^2', r'3x^2-27'), ('3x', r'3x(x-3)=3x^2-9x', r'9x-27'), ('9', r'9(x-3)=9x-27', '0')],
    r'(x-3)(x^2+3x+9)=x^3-27', r'\(x^2+3x+9\)'),
    [(r'Divisionen ger \(\boxed{x^2+2x+4}\)', r'Divisionen ger \(\boxed{x^2+3x+9}\)')], None)
D['4.265', 'b'] = (r'\((x^3-8)/(x-2)\)', r'\((x^3+8)/(x+2)\)', 'x^2-2x+4', pdiv([
    ('x^2', r'x^2(x+2)=x^3+2x^2', r'-2x^2+8'), ('-2x', r'-2x(x+2)=-2x^2-4x', r'4x+8'), ('4', r'4(x+2)=4x+8', '0')],
    r'(x+2)(x^2-2x+4)=x^3+8', r'\(x^2-2x+4\)'),
    [(r'Kvoten är \(\boxed{x^2+2x+4}\)', r'Kvoten är \(\boxed{x^2-2x+4}\)')], None)
D['4.181', 'a'] = (r'\(\frac{x^4+3x^2+2}{x^2+1}\)', r'\(\frac{x^4+5x^2+6}{x^2+2}\)', 'x^2+3', pdiv([
    ('x^2', r'x^2(x^2+2)=x^4+2x^2', r'3x^2+6'), ('3', r'3(x^2+2)=3x^2+6', '0')],
    r'(x^2+2)(x^2+3)=x^4+5x^2+6', r'\(x^2+3\), rest 0'),
    [(r'Kvoten är \(\boxed{x^2+2}\), rest 0', r'Kvoten är \(\boxed{x^2+3}\), rest 0')], None)
B312 = [('2x^2', r'2x^2(x+3)=2x^3+6x^2', r'-5x^2-13x+6'), ('-5x', r'-5x(x+3)=-5x^2-15x', r'2x+6'),
        ('2', r'2(x+3)=2x+6', '0')]
D['4.312', 'b'] = (r'\((2x^3+x^2-8x-4)/(x+2)\)', r'\((2x^3+x^2-13x+6)/(x+3)\)', ['2*x^2-5*x+2', 0], facit(
    [li(r'Nästa term i kvoten är \(' + a + r'\)', mt(r + r'\quad\Rightarrow\quad\text{kvar: }' + k)) for a, r, k in B312],
    r'kvoten \(2x^2-5x+2\), rest 0'), '4.312', None)


def huvud_4312(s):
    """4.312: b-delens steg står efter a-delens i samma steglista, med ”b) ” i första rubriken."""
    i = s.index('<li><p class="facit-rubrik">b) ')
    j = s.index('</ol>', i)
    nya = ''.join(li((r'b) ' if n == 0 else '') + r'Nästa term i kvoten är \(' + a + r'\)',
                     mt(r + r'\quad\Rightarrow\quad\text{kvar: }' + k)) for n, (a, r, k) in enumerate(B312))
    s = s[:i] + nya + s[j:]
    gam = r'b) kvoten \(2x^2-3x-2\), rest 0'
    assert s.count(gam) == 1
    return s.replace(gam, r'b) kvoten \(2x^2-5x+2\), rest 0')


def norm(h):
    return re.sub(r'\s+', ' ', h or '').strip()


def main():
    skriv = '--skriv' in sys.argv
    fil = ROT / 'uppgiftermato2.js'
    src = fil.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    Q = {u['id']: u for u in bank}
    nya, antal = {}, 0
    for (id_, et), (gt, nt, rs, ds, huv, fmt) in D.items():
        u = nya.get(id_) or copy.deepcopy(Q[id_])
        i = next(k for k, d in enumerate(u['spelDelar']) if d['etikett'] == et)
        d = u['spelDelar'][i]
        if gt not in d['fraga']:
            assert nt in d['fraga'], (id_, et, 'okänd fråga')
            print(f'{id_}{et}: redan bytt')
            continue
        assert u['t'].count(gt) == 1, (id_, et, 't')
        u['t'] = u['t'].replace(gt, nt)
        gammal_ds = d['s']
        d['fraga'] = d['fraga'].replace(gt, nt)
        d['s'] = ds
        u['rättSvar'][i] = rs
        if fmt:
            u['svarFormat'][i] = fmt
        if huv == 'del':
            assert u['s'].count(gammal_ds) == 1, (id_, et, 'delfacit finns inte i huvudfacit')
            u['s'] = u['s'].replace(gammal_ds, ds)
        elif huv == '4.312':
            u['s'] = huvud_4312(u['s'])
        else:
            for g, n in huv:
                assert u['s'].count(g) == 1, (id_, et, g)
                u['s'] = u['s'].replace(g, n)
        nya[id_] = u
        antal += 1
    # Kontroller: inga identiska delkort kvar, inga nya krockar, inget gammalt uttryck kvar i den ändrade uppgiften
    alla = [nya.get(u['id'], u) for u in bank]
    sett = {}
    for u in alla:
        if u.get('historisk'):
            continue
        for d in u.get('spelDelar') or []:
            k = norm(d.get('t') or ((u.get('spelIntro') or '') + (d.get('fraga') or '')))
            if len(k) > 20 and k in sett and sett[k] != u['id']:
                raise AssertionError(f'{u["id"]}{d["etikett"]} är identiskt med ett delkort i {sett[k]}')
            sett.setdefault(k, u['id'])
    for (id_, et), (gt, nt, *_ ) in D.items():
        u = nya.get(id_)
        if u is None:
            continue
        rest = json.dumps({k: v for k, v in u.items() if k not in ('t', 's', 'spelDelar')}, ensure_ascii=False)
        if json.dumps(gt, ensure_ascii=False)[1:-1] in rest:
            print(f'OBS {id_}: {gt} finns kvar i övriga fält')
        assert '<p></p>' not in u['s'] + u['t']
    print(f'uppgiftermato2.js: {antal} delkort i {len(nya)} uppgifter')
    if skriv and nya:
        fil.write_text(ersatt(src, nya), encoding='utf-8', newline='')


if __name__ == '__main__':
    main()
