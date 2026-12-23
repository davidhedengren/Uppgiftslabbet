# Omgång 71: "Antag" blir "Anta" i alla sex bankerna, och ord som kvarvarande, återstående, aktuell
# och Betrakta byts mot vardagligare ord där meningen blir lättare. Ma1 2.631 hade formler mitt i enheten.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'rättSvar')
KORT = {
    ('ma1', '2.631'): [(r'vid 0 °\(C=32\) °F och kokar vid 100 °\(C=212\) °F', 'vid 0 °C, som är 32 °F, och kokar vid 100 °C, som är 212 °F')],
    ('mato1', '2.1537'): [(r') och Logaritmlagen', r') och logaritmlagen')],
    ('mato1', '2.1523'): [(r') och Logaritmlagen', r') och logaritmlagen')],
    ('mato2', '2.754'): [(r') och Derivatan', r') och derivatan')],
    ('fy1', '2.267'): [('Vi använder frågans givna samband. Sträckan har två värdesiffror och farten tre; två värdesiffror är en lämplig precision i slutsvaret.',
                        'Sträckan har två värdesiffror och farten tre. Svaret får därför två värdesiffror.')],
    ('fy1', '2.249'): [('så två är en lämplig precision i slutsvaret', 'så svaret får också två')],
    ('fy1', '2.41'): [('kan inledningsvis sjunka', 'kan sjunka först')],
    ('fy1', '2.48'): [('upptäcka och åtgärda det kvarvarande felet', 'upptäcka och rätta till det fel som blir kvar')],
    ('fy1', '2.100'): [('Densiteten räcker dock inte ensam för säker ämnesidentifiering.', 'Densiteten räcker ändå inte ensam för att vara säker på vilket ämne det är.')],
    ('fy1', '2.116'): [('den angivna graniten', 'graniten i uppgiften'), ('Densitetsvärdet skiljer dem alltså inte åt.', 'Det går alltså inte att skilja dem åt på densiteten.')],
    ('fy1', '3.108'): [('Slutligen joggar han den återstående sträckan till huset', 'Till sist joggar han resten av vägen till huset')],
    ('fy1', '3.109'): [('tycks kurvan närma sig', 'verkar kurvan närma sig')],
    ('fy1', '4.347'): [('gäller på den aktuella planeten', 'gäller på planeten i uppgiften')],
    ('fy1', '4.118'): [('Vad händer vid den aktuella inbromsningen?', 'Vad händer med lådan vid den här inbromsningen?')],
    ('fy1', '4.136'): [('Betrakta hopparen och fallskärmen tillsammans.', 'Räkna hopparen och fallskärmen som ett enda föremål.')],
    ('fy1', '4.422'): [('Betrakta hopparen och skärmen tillsammans.', 'Räkna hopparen och skärmen som ett enda föremål.')],
    ('fy1', '4.200'): [('Betrakta endast den övre boken.', 'Frågorna gäller den övre boken.')],
    ('fy1', '6.66'): [('Lufttrycket antas lika på alla aktuella höjder.', 'Anta att lufttrycket är lika stort på alla höjder.')],
    ('fy1', '8.431'): [('Den återstående tråden', 'Resten av tråden')],
    ('fy1', '9.169'): [('Betrakta källan som punktformig och bortse', 'Räkna källan som en punkt och bortse')],
    ('fy1', '9.430'): [('Det kan bara den svaga kraften åstadkomma', 'Det kan bara den svaga kraften göra')],
    ('fy1', '3.197'): [('Bestäm medelaccelerationen under de följande 5,0 s för vart och ett av de angivna slutvärdena.',
                        'Bestäm medelaccelerationen under de följande 5,0 s i varje fall.')],
    ('fy2', '2.483'): [('Den kvarvarande kulan svänger', 'Kulan som sitter kvar svänger')],
    ('fy2', '4.59'): [('Betrakta båda stjärnorna som svartkroppar.', 'Räkna båda stjärnorna som svartkroppar.')],
    ('fy2', '3.593'): [('Vid den aktuella frekvensen', 'Vid kretsens frekvens')],
    ('ma1', '1.18'): [('uttryck för återstående area i cm²', 'uttryck för arean som är kvar, i cm²')],
    ('ma1', '1.1857'): [('uttryck för den återstående arean och', 'uttryck för arean som är kvar och')],
    ('ma1', '2.19'): [('Ett batteris återstående energi i wattimmar beskrivs av', 'Energin som är kvar i ett batteri, i wattimmar, beskrivs av')],
    ('ma1', '2.343'): [('Två modeller beskriver återstående energi i ett batterisystem, i Wh:', 'Två modeller beskriver hur mycket energi som är kvar i ett batterisystem, i Wh:')],
    ('ma1', '2.347'): [('Två modeller för återstående vatten är', 'Två modeller för hur mycket vatten som är kvar är')],
    ('ma1', '3.202'): [('0,5 % på kvarvarande skuld', '0,5 % på den skuld som är kvar')],
    ('ma1', '3.410'): [('den kvarvarande andelen 64 %', 'andelen som är kvar, 64 %,'), ('Den kvarvarande andelen kan', 'Andelen som är kvar kan')],
    ('ma1', '7.79'): [('förhållandet mellan de kvarvarande mängderna A och B', 'förhållandet mellan mängderna A och B')],
    ('ma1', '7.219'): [('med den aktuella lasten', 'med lasten')],
    ('matf1', '4.515'): [('Beskriv den kvarvarande andelen', 'Skriv andelen som är kvar')],
    ('matf1', '4.565'): [('av det aktuella antalet atomer', 'av antalet atomer som finns kvar')],
    ('matf1', '4.668'): [('0,05 gånger den aktuella volymen i liter', '0,05 gånger volymen i liter')],
    ('mato1', '2.224'): [('Bestäm \\(a\\) exakt och approximativt.', 'Bestäm \\(a\\) exakt och som närmevärde.')],
    ('mato1', '3.522'): [('Bestäm bollens största höjd och när den uppnås.', 'Bestäm bollens största höjd och när bollen är där.')],
    ('mato1', '4.193'): [('Varje anläggning måste dock byggas i heltal och dessutom får högst 7 anläggningar byggas totalt.',
                         'Men det går bara att bygga hela anläggningar, och högst 7 anläggningar får byggas totalt.')],
    ('mato1', '4.243'): [('bestäm de återstående vinklarna', 'bestäm de andra vinklarna')],
    ('mato1', '1.890'): [('Skriv den återstående figurens omkrets i cm', 'Skriv den nya figurens omkrets i cm')],
    ('mato1', '1.903'): [('Den kvarvarande kvadratens sida', 'Sidan i kvadraten som är kvar'), ('på den kvarvarande kvadraten', 'på kvadraten som är kvar')],
    ('mato1', '1.1109'): [('Förkortningen förutsatte dock att', 'Men förkortningen krävde att')],
    ('mato1', '1.1271'): [('Den kvarvarande arean är 26.', 'Arean som är kvar är 26.'), ('>Kvarvarande area<', '>Arean som är kvar<')],
    # Storheter med index i löpande text som formler.
    ('fy1', '4.264'): [('N = F_g och dragkraften = friktionen.', r'\(N=F_g\), och dragkraften är lika stor som friktionen.')],
    ('fy1', '4.309'): [('tyngdpunktens koordinat x_T.', r'tyngdpunktens koordinat \(x_T\).')],
    ('fy1', '5.169'): [('<p>P_gas gäller gasens rörelseenergi relativt raketen. Fv är', r'<p>\(P_{\text{gas}}\) gäller gasens rörelseenergi relativt raketen. \(Fv\) är')],
    ('fy1', '7.136'): [('Båda energimängderna är mL_f.', r'Samma massa smälter och fryser. Energin är \(l_sm\) båda gångerna.')],
    ('fy2', '3.423'): [('X_C minskar när', r'\(X_C\) minskar när'), ('som X_L för', r'som \(X_L\) för')],
    ('fy2', '3.425'): [('X_C halveras', r'\(X_C\) halveras'), ('där X_L fördubblas', r'där \(X_L\) fördubblas')],
    ('fy2', '3.426'): [('X_C är liten', r'\(X_C\) är liten'), ('X_C är stor', r'\(X_C\) är stor')],
    ('ma1', '3.167'): [('rita y = 18 000 · 1,095^x och y = 30 000 och läsa av skärningen, x ≈ 5,6.',
                        r'rita \(y=18\,000\cdot1{,}095^x\) och \(y=30\,000\) och läsa av skärningen, \(x\approx5{,}6\).')],
    ('ma1', '7.52'): [('med faktorn k_d<', r'med faktorn \(k_d\)<')],
    ('mato1', '4.814'): [('större än 6{,}43 är 7', 'större än 6,43 är 7')],
}


def byt(o, regler, hand):
    for k, v in o.items():
        if isinstance(v, str):
            if k not in FALT:
                continue
            n = re.sub(r'(?<![^\W\d_])([Aa])ntag(?![^\W\d_])', r'\1nta', v)
            for a, b in regler:
                m = re.compile(re.escape(a).replace(r'\ ', '[ \u00a0]'))
                if m.search(n):
                    hand.add(a)
                    n = m.sub(lambda _: b, n)
            o[k] = n
        elif isinstance(v, list) and k in ('spelDelar', 'alternativ'):
            for d in v:
                if isinstance(d, dict):
                    byt(d, regler, hand)


def main(skriv, ex):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = k.kopia(uid)
            hand = set()
            regler = KORT.get((kurs, uid), [])
            byt(q, regler, hand)
            if ex:
                for a, _ in regler:
                    if a not in hand:
                        print('SAKNAS', kurs, uid, a[:70])
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--ex' in sys.argv)
