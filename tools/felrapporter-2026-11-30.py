"""Felrapporter 2026-11-30 08:10 (Ma4 4.624 och 6.19, Ma2 2.1098). Fy1 4.760: tools/fy1-figur-4760-2026-11-30.py.

  python tools/felrapporter-2026-11-30.py [--skriv]
"""
import copy
import importlib.util
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'sprak'))
from sprakverktyg import Bank  # noqa: E402

_s = importlib.util.spec_from_file_location('rev', os.path.join(HERE, 'sprak', 'fy1_revision_2026-11-27.py'))
REV = importlib.util.module_from_spec(_s)
sys.argv_spar = sys.argv
_s.loader.exec_module(REV)


def ma4_4_624(u):
    # Lärare: ”Frågas efter positivt eller negativt. Man får fel om man skriver positivt.” Tecknet hade formatet
    # uttryck (algebraisk jämförelse), så ”positivt” jämfördes som symboler. Nu textsvar, och Kunskapsgymmet godtar
    # positiv/positivt och negativ/negativt. ”med tre decimaler” flyttat till kgInstruktion (rena uppgifter).
    u['t'] = ('<p>Avgör först, utan att räkna, om integralen</p><p>\\[\\int_0^4 \\frac{\\sin x}{1+x^2}\\,dx\\]</p>'
              '<p>är positiv eller negativ. Bestäm sedan integralens värde.</p>')
    u['kgInstruktion'] = 'Ange integralens värde med tre decimaler.'
    u['svarFormat'] = [None, 'numeriskt']
    u['ledtrad'] = ('<p>Skissa grafen till \\(\\sin x/(1+x^2)\\) mellan 0 och 4. Är ytan ovanför eller under x-axeln '
                    'störst? Använd sedan räknare eller GeoGebra för värdet.</p>')
    u['s'] = u['s'].replace('Grafiskt kan man först bedöma att de positiva bidragen dominerar.',
                            'Grafen ligger ovanför x-axeln mellan 0 och π och under den mellan π och 4. Nämnaren '
                            '\\(1+x^2\\) är mycket större när x &gt; π, så den negativa delen är liten och integralen är '
                            'positiv.')
    u['s'] = u['s'].replace('Numeriskt fås', 'Med räknare eller GeoGebra fås')


def ma4_6_19(u):
    # Lärare: ”Tror inte att partiell integration ingår i matematik fortsättning nivå 2.” Integranden är derivatan av
    # x·sin x, men det kräver en idé som eleverna inte möter i Ma4. Nu visar eleven först med produktregeln (Ma4) att
    # F(x) = x·sin x är en primitiv funktion och beräknar sedan integralen. Svaret π/2 är oförändrat.
    u['t'] = ('<p>Visa att \\(F(x)=x\\sin x\\) är en primitiv funktion till \\(f(x)=x\\cos x+\\sin x\\). Beräkna '
              'sedan \\(\\displaystyle\\int_0^{\\pi/2}(x\\cos x+\\sin x)\\,dx\\) exakt.</p>')
    u['ledtrad'] = '<p>Derivera \\(x\\sin x\\) med produktregeln och jämför med integranden.</p>'
    u['s'] = ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
              '<li><p class="facit-rubrik">Produktregeln: \\((uv)\'=u\'v+uv\'\\)</p><div class="facit-matte">'
              '\\[F\'(x)=1\\cdot\\sin x+x\\cos x=x\\cos x+\\sin x=f(x)\\]</div><p>Alltså är F en primitiv funktion '
              'till f.</p></li>'
              '<li><p class="facit-rubrik">Integralen med primitiv funktion: \\(\\int_a^b f(x)\\,dx=F(b)-F(a)\\)</p>'
              '<div class="facit-matte">\\[\\int_0^{\\pi/2}(x\\cos x+\\sin x)\\,dx=\\Big[x\\sin x\\Big]_0^{\\pi/2}'
              '=\\frac\\pi2\\cdot\\sin\\frac\\pi2-0=\\frac\\pi2\\]</div></li></ol>'
              '<p class="facit-svar"><strong>Svar:</strong> \\(\\pi/2\\).</p></div>')
    u['formaga'] = ['procedur', 'resonemang']


def ma2_2_1098(u):
    # ”Frågan är otydlig”: svarsfälten hette ”större än” och ”mindre än”, så det större talet (4) hamnade lätt i
    # fältet ”större än”. Nu heter fälten efter talen. ”Lös uppgiften utan miniräknare.” bort (flaggan räcker).
    u['t'] = '<p>Mellan vilka två heltal som följer på varandra ligger \\(\\lg 4500\\)?</p>'
    u['svarEtiketter'] = ['mindre heltal', 'större heltal']
    u['kgInstruktion'] = 'Skriv det mindre heltalet först.'


def ordsvar_som_text(u):
    """Samma fel som 4.624 i fler uppgifter: ett ordsvar (positiv, divergerar, arbete …) med formatet uttryck
    jämfördes algebraiskt. Utan format rättas det som text (textSvarRatt), som godtar böjningar och synonymer."""
    rs, fm = u['rättSvar'], u['svarFormat']
    if isinstance(rs, list):
        u['svarFormat'] = [None if isinstance(r, str) and f == 'uttryck' and r.replace(' ', '').isalpha() else f
                           for r, f in zip(rs, fm)]
    elif isinstance(rs, str) and fm == 'uttryck':
        u['svarFormat'] = None


JOBB = {'mato2': {'4.624': ma4_4_624, '6.19': ma4_6_19, '4.623': ordsvar_som_text, '4.626': ordsvar_som_text},
        'ma2': {'2.1098': ma2_2_1098},
        'mato1': {'3.506': ordsvar_som_text},
        'matf1': {'3.37': ordsvar_som_text, '3.60': ordsvar_som_text, '3.61': ordsvar_som_text, '3.87': ordsvar_som_text}}


def main():
    for kod, jobb in JOBB.items():
        b = Bank(kod)
        Q = {u['id']: u for u in b.arr}
        for id_, f in jobb.items():
            u = copy.deepcopy(Q[id_])
            f(u)
            b.byte[id_] = REV.objekttext(b, id_, u)
            json.loads(b.byte[id_])
        print(kod, len(b.byte), 'uppgifter', '(skrivet)' if '--skriv' in sys.argv else '(torrkörning)')
        if '--skriv' in sys.argv:
            b.spara()


if __name__ == '__main__':
    main()
