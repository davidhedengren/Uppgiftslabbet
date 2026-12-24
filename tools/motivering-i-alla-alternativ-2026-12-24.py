r"""Kvalitetslyftet omgång 242: motiveringen avslöjar inte det rätta svaret.

I flervalskorten nedan hade alla felaktiga alternativ en motivering med "eftersom", men inte det rätta. Då syns det
rätta svaret på formen. Nu har antingen alla alternativ en motivering eller inget.

    python -X utf8 tools/motivering-i-alla-alternativ-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FP = r'f^{\prime}'
# kurs -> kort (med ev. del) -> [(gammalt alternativ, nytt alternativ)]
ALT = {
    'fy1': {
        '4.762': [('B får tre gånger så stor acceleration eftersom tyngdkraften är större.', 'B får tre gånger så stor acceleration.'),
                  ('Ingen av bollarna accelererar eftersom de faller fritt.', 'Ingen av bollarna accelererar.'),
                  ('A får tre gånger så stor acceleration eftersom massan är mindre.', 'A får tre gånger så stor acceleration.')],
        '4.763': [('A, eftersom den rör sig mot tyngdkraften.', 'A påverkas av störst tyngdkraft.'), ('C, eftersom den rör sig i tyngdkraftens riktning.', 'C påverkas av störst tyngdkraft.'),
                  ('B, eftersom den står stilla just då.', 'B påverkas av störst tyngdkraft.')],
        '4.882': [('Nästan lika stor, bara lite mindre', 'Nästan lika stor'), ('Noll, eftersom planet är i luften', 'Noll'),
                  ('Större, eftersom planet är högre upp', 'Dubbelt så stor')],
        '4.1151': [('Större än tyngdkraften, eftersom hissen rör sig uppåt.', 'Större än tyngdkraften.'),
                   ('Mindre än tyngdkraften, eftersom linan bara behöver hjälpa till.', 'Mindre än tyngdkraften.'),
                   ('Noll, eftersom farten inte ändras.', 'Noll.')],
        '6.558': [('Lika stort vid alla tre', 'Lika stort överallt, eftersom djupet är lika')],
        '8.54d': [('De blir större, eftersom strömmen fördelas på färre grenar.', 'De blir större.'), ('De blir noll eftersom en annan gren har brutits.', 'De blir noll.')],
    },
    'fy2': {
        '3.639': [('Protonen får störst rörelseenergi eftersom den har störst massa.', 'Protonen får störst rörelseenergi, men elektronen får störst fart.'),
                  ('De får lika stor fart eftersom laddningarna är lika stora.', 'De får lika stor fart, men protonen får störst rörelseenergi.'),
                  ('Elektronen får störst rörelseenergi eftersom den är lättast.', 'Elektronen får både störst rörelseenergi och störst fart.')],
        '4.520': [('Våglängderna är lika, eftersom farten är densamma', 'Våglängderna är lika långa')],
    },
    'ma1': {
        '2.550a': [('Ja. Volymen är 0 vid start och ökar med 0,15 liter varje sekund.', 'Ja, eftersom volymen börjar på 0 och ökar jämnt.')],
        '2.551a': [('Ja. Volymen är 0 vid start och ökar med 0,12 liter varje sekund.', 'Ja, eftersom volymen börjar på 0 och ökar jämnt.')],
        '2.552a': [('Nej. Vid tiden 0 finns redan vatten i tanken.', 'Nej, eftersom det redan finns vatten i tanken vid tiden 0.')],
        '6.23': [('Den avklippta \\(y\\)-axeln gör att skillnaden ser större ut än den är.',
                  'Skillnaden ser större ut än den är, eftersom \\(y\\)-axeln är avklippt.')],
        '5.677': [('Skillnaden kan bero på mätmetoden. Båda klasserna måste mäta på samma sätt innan man kan jämföra.',
                   'Man kan inte jämföra klasserna, eftersom de har mätt på olika sätt.')],
    },
    'mato1': {
        '1.925': [('Ja, nivån ändras utan hopp.', 'Ja, eftersom nivån ändras utan hopp.')],
        '1.954': [('Nej, andra funktioner', 'Nej, eftersom andra funktioner')],
        '1.1434': [('Ja, eftersom portot finns för alla vikter.', 'Ja, portot finns för alla vikter.'),
                   ('Ja, eftersom 44 kr är', 'Ja, 44 kr är'), ('Nej, eftersom portot inte finns för 50 g.', 'Nej, portot finns inte för 50 g.')],
        '2.1234': [(rf'Nej, \({FP}(x)-g^{{\prime}}(x)\) är alltid positiv.', rf'Nej, eftersom \({FP}(x)-g^{{\prime}}(x)\) alltid är positiv.')],
        '2.1248': [(rf'\({FP}(2)\) finns inte. Vänster och höger lutning skiljer sig.',
                    rf'\({FP}(2)\) finns inte, eftersom vänster och höger lutning skiljer sig.')],
        '3.1160': [('Nej, lutningen är', 'Nej, eftersom lutningen är')],
        '3.1164': [(rf'Ja, \({FP}(0)=0\) eftersom grafen går genom origo.', rf'Ja, \({FP}(0)=0\). Grafen går genom origo.'),
                   ('Ja, eftersom grafen saknar hörn och hopp.', 'Ja. Grafen saknar hörn och hopp.'),
                   (r'Nej, eftersom \(f\) inte är definierad för negativa \(x\).', r'Nej. \(f\) är inte definierad för negativa \(x\).')],
        '3.1200': [('Nej, alla funktioner', 'Nej, eftersom alla funktioner')],
        '3.1226': [(r'Båda, på vart och ett av intervallen \(x\lt0\) och \(x\gt0\).', 'Båda, eftersom konstanten får vara olika på de två intervallen.')],
        '3.1242': [('Maximum nås vid \\(x=2\\), men dess höjd är okänd.', rf'Maximum nås vid \(x=2\), eftersom \({FP}\) byter från plus till minus där.')],
        '3.1287': [('Ja, eftersom lutningen är 2 på båda sidor.', 'Ja, lutningen är 2 på båda sidor.'),
                   ('Ja, eftersom \\(f(1)=3\\) är definierat.', 'Ja, \\(f(1)=3\\) är definierat.'),
                   ('Nej, eftersom en rät linje aldrig är deriverbar.', 'Nej, en rät linje är aldrig deriverbar.')],
    },
}


def byt(objekt, par, id_):
    """Byter alternativtexten och håller rättSvar lika med det rätta alternativet."""
    for gammalt, nytt in par:
        for a in objekt['alternativ']:
            if a['txt'] == gammalt or (gammalt in a['txt'] and nytt not in a['txt']):
                fore = a['txt']
                a['txt'] = fore.replace(gammalt, nytt)
                if objekt.get('rättSvar') == fore:
                    objekt['rättSvar'] = a['txt']
                break
        else:
            assert any(nytt in a['txt'] for a in objekt['alternativ']), f'{id_}: saknar {gammalt}'


if __name__ == '__main__':
    for kurs, kort in ALT.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            del_ = id_[-1] if id_[-1].isalpha() else ''
            q = k.kopia(id_[:-1] if del_ else id_)
            byt(next(d for d in q['spelDelar'] if d['etikett'][0] == del_) if del_ else q, par, id_)
            k.byt(q)
        k.spara('--skriv' in sys.argv)
