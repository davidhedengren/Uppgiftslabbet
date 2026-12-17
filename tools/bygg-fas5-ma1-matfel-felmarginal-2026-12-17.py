r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `matfel_felmarginal` (Mätfel och felmarginal, 38 uppgifter).
Femte området i kapitel 7.

Brister:
- Mallrubriken ”Intervall: mätvärdet minus och plus osäkerheten” stod i tretton facit (två gånger i 7.139), och
  ”Relativt fel: absolut fel / värdet” i fem. Nu säger varje rubrik vad som görs med just de talen.
- 7.442–7.449 delade ledtråden ”Toleransen ± anger hur mycket måttet får avvika …”, också i 7.445 och 7.447 som
  handlar om mätfel. 7.450–7.453 delade ”Jämför mätvärdet med det tillåtna intervallet …”, också i 7.451
  (slumpmässiga fel), 7.452 (systematiskt fel) och 7.453 (antal decimaler). Alla har nu egna ledtrådar.
- Figurerna i 7.133, 7.139 och 7.141 visade svaret (intervallets gränser). Gränserna är nu frågetecken.
- 7.17 hade två d)-rader i uppgiften. 7.132 hade en punkt efter en formel på egen rad. 7.533 hade en felskriven
  slutsats och ett avrundningskrav i kgInstruktion.
- Facit saknade rubriker i ungefär hälften av uppgifterna (7.17, 7.29, 7.75, 7.132, 7.134, 7.136, 7.138, 7.140,
  7.188, 7.446, 7.451, 7.453, 7.533).
- Abstrakta tal utan sammanhang (”Ett mätvärde är 60 …”) och nästan lika kort har fått egna sammanhang:

  | Uppgift | Nu | Svar |
  |---|---|---|
  | 7.184 | fisk 50 ± 1 cm | 2 % |
  | 7.185 | bord 80 ± 2 cm och rum 400 ± 10 cm | samma, 2,5 % |
  | 7.186 | personvåg 90 kg, 1 % | 0,9 kg |
  | 7.187 | 125 g salt, högst 2 % | 2,5 g |
  | 7.188 | bensinpump 40 liter, 0,5 % (var samma svar som 7.75 a) | 39,8–40,2 liter |
  | 7.189 | barn 12,4 ± 0,2 kg | 12,6 kg |
  | 7.190 | hink 8 ± 0,5 liter | 7,5 liter |
  | 7.191 | flaska 250 ± 5 ml | nej |
  | 7.192 | stege 3,75 ± 0,05 m | 3,70 och 3,80 m |
  | 7.193 | hundens mankhöjd 46–50 cm | 48 ± 2 cm |
  | 7.443 | borrhål 24 mm ± 0,4 mm (var samma mått som 7.442) | 23,6 mm |

- 7.184 godtog ”0,02 %” (svarFormat procent) och 7.75 a godtog 59,8 cm (toleransen 0,1, kravets gräns i b). Båda
  rättas nu exakt.
- 7.05 behåller sina fyra kommenterade alternativ (ma1-samband-matning-2026-11-02).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-matfel-felmarginal-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'matfel_felmarginal'


def tal(varde, enhet, **o):
    return dict(rättSvar=varde, tolerans=1e-9, svarFormat='numeriskt', svarEnhet=enhet, **o)


def flera(varden, enheter, **o):
    n = len(varden)
    return dict(rättSvar=varden, tolerans=[1e-9] * n, svarFormat=['numeriskt'] * n, svarEnhet=enheter, **o)


def bt(g, *par):
    """Byt fraser i den gamla uppgiftstexten (figuren behålls). Mellanslag matchar även hårt mellanslag."""
    t = g['t']
    for gammal, ny in par:
        mon = re.escape(gammal).replace(r'\ ', '[ \u00a0]')
        assert len(re.findall(mon, t)) == 1, (g['id'], gammal)
        t = re.sub(mon, lambda _m: ny, t)
    return t


def alt(*rader):
    return [dict(txt=txt, ratt=True) if kom is None else dict(txt=txt, ratt=False, kommentar=kom)
            for txt, kom in rader]


# --- Mätvärde och osäkerhetsintervall ------------------------------------------------------------------------------

def u_7_05(g):
    har(g, 'Två mätningar är 10,0 ± 0,1 cm och 10,2 ± 0,1 cm.')
    steg = [li('Skriv båda mätningarna som intervall', mt(r'10{,}0\pm0{,}1:\ 9{,}9\text{ till }10{,}1\text{ cm}'),
               mt(r'10{,}2\pm0{,}1:\ 10{,}1\text{ till }10{,}3\text{ cm}')),
            li('Jämför ändpunkterna', p('Det första intervallet slutar vid 10,1 cm, precis där det andra börjar. '
                                        'Intervallen har bara den punkten gemensamt.')),
            li('Vad betyder det för pennan?', p('Båda mätningarna kan bara stämma om pennan är 10,1 cm lång.'))]
    return enkel(steg, 'Intervallen möts i 10,1 cm.',
                 t='Två elever mäter samma penna. Den ena får 10,0 ± 0,1 cm och den andra 10,2 ± 0,1 cm. Vilket '
                   'påstående stämmer?')


def u_7_29(g):
    har(g, 'Ange mellan vilka värden det verkliga måttet bedöms ligga.')
    a = [li('Pallen kan vara 0,5 cm kortare eller längre', mt(r'50{,}0-0{,}5=49{,}5'), mt(r'50{,}0+0{,}5=50{,}5'))]
    b = [li('Säcken kan väga 0,2 kg mindre eller mer', mt(r'12{,}0-0{,}2=11{,}8'), mt(r'12{,}0+0{,}2=12{,}2'))]
    c = [li('Mängden kan vara 2 ml mindre eller mer', mt(r'100-2=98'), mt(r'100+2=102'))]
    return flerdel([(r'En pall mäts till 50,0 cm med osäkerheten \(\pm0{,}5\) cm.', a, '49,5–50,5 cm.',
                     'Hur mycket kortare och hur mycket längre än 50,0 cm kan pallen vara?', ''),
                    (r'En säck potatis vägs till 12,0 kg med osäkerheten \(\pm0{,}2\) kg.', b, '11,8–12,2 kg.',
                     'Hur mycket mindre och hur mycket mer än 12,0 kg kan säcken väga?', ''),
                    (r'Ett mätglas visar 100 ml med osäkerheten \(\pm2\) ml.', c, '98–102 ml.',
                     'Hur mycket mindre och hur mycket mer än 100 ml kan det vara?', '')],
                   intro='Ange mellan vilka värden det verkliga värdet kan ligga.')


def u_7_75(g):
    har(g, 'och ska monteras efter varandra.')
    intro = (r'Ett bordsben görs av två rörbitar som svetsas ihop ände mot ände. Bitarna mäts till '
             r'\(42{,}0\pm0{,}2\) cm och \(18{,}0\pm0{,}1\) cm.')
    a = [li('Kortaste benet: båda bitarna så korta som möjligt', mt(r'41{,}8+17{,}9=59{,}7\text{ cm}')),
         li('Längsta benet: båda bitarna så långa som möjligt', mt(r'42{,}2+18{,}1=60{,}3\text{ cm}'))]
    b = [li(r'Kravet \(60{,}0\pm0{,}2\) cm som intervall', mt(r'59{,}8\text{ till }60{,}2\text{ cm}')),
         li('Benets möjliga längder', mt(r'41{,}8+17{,}9=59{,}7\text{ cm}'), mt(r'42{,}2+18{,}1=60{,}3\text{ cm}'),
            p('Benet kan bli upp till 0,3 cm för kort eller för långt, men kravet tillåter bara 0,2 cm.'))]
    return flerdel([('Bestäm den minsta och den största möjliga längden på bordsbenet.', a,
                     'Mellan 59,7 cm och 60,3 cm.',
                     'Lägg ihop de minsta längderna för det kortaste benet och de största för det längsta.', ''),
                    (r'Bordsbenet ska vara \(60{,}0\pm0{,}2\) cm långt. Kan man vara säker på att det blir det? '
                     'Motivera.', b, 'Nej, benet kan bli 59,7 cm eller 60,3 cm, och det ligger utanför kravet.',
                     'Hur mycket kan de två bitarnas fel bli tillsammans i värsta fall? Jämför med vad kravet '
                     'tillåter.', '')],
                   intro=intro, ledtrad='I värsta fall är båda bitarna för korta, eller båda för långa.',
                   # Toleransen 0,1 godtog 59,8 cm, som är kravets gräns i b), som minsta längd.
                   tolerans=[[1e-9, 1e-9], None])


def u_7_90(g):
    har(g, 'Ett instrument har osäkerheten ±0,5 mm och visar 83,2 mm.')
    steg = [li('Gå 0,5 mm åt vardera hållet från 83,2 mm', mt(r'83{,}2-0{,}5=82{,}7'), mt(r'83{,}2+0{,}5=83{,}7'))]
    return enkel(steg, '82,7–83,7 mm',
                 t='Ett mätinstrument visar 83,2 mm och har osäkerheten ±0,5 mm. Mellan vilka värden ligger den '
                   'verkliga längden?')


def u_7_133(g):
    har(g, 'En längd mäts till 48,0 cm med en möjlig mätosäkerhet på ±0,2 cm.')
    steg = [li('Längden kan vara 0,2 cm kortare eller längre än 48,0 cm',
               mt(r'48{,}0-0{,}2=47{,}8'), mt(r'48{,}0+0{,}2=48{,}2'))]
    t = bt(g, ('aria-label="Tallinje där intervallet 47,8 till 48,2 cm är markerat"',
               'aria-label="Tallinje med mätvärdet 48,0 cm i mitten av ett osäkerhetsintervall vars gränser är '
               'okända"'),
           ('>47,8<', '>?<'), ('>48,2<', '>?<'))
    return dict(enkel(steg, '47,8–48,2 cm'), t=t)


def u_7_134(g):
    har(g, 'En rektangulär platta ska ha måtten 12,4 cm × 8,6 cm.')
    steg = [li('Arean som ska garanteras', mt(r'106{,}64-1{,}50=105{,}14'), mt(r'106{,}64+1{,}50=108{,}14'),
               p('Arean måste ligga mellan 105,14 cm² och 108,14 cm².')),
            li(r'Största area: båda sidorna \(t\) cm för långa', mt(r'(12{,}4+t)(8{,}6+t)=108{,}14'),
               mt(r'106{,}64+21t+t^2=108{,}14'), mt(r't^2+21t-1{,}5=0'),
               p('Ekvationen kan också lösas grafiskt i GeoGebra: rita \\(y=(12{,}4+x)(8{,}6+x)\\) och '
                 '\\(y=108{,}14\\) och läs av skärningspunkten.')),
            li(r'pq-formeln: \(t=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
               al(r't=-10{,}5+\sqrt{10{,}5^2+1{,}5}', r'\phantom{t}=-10{,}5+\sqrt{111{,}75}',
                  r'\phantom{t}\approx0{,}07119'),
               p('Den andra roten är negativ och kan inte vara en felmarginal.')),
            li(r'Minsta area: båda sidorna \(t\) cm för korta', mt(r'(12{,}4-t)(8{,}6-t)=105{,}14'),
               mt(r't^2-21t+1{,}5=0'),
               al(r't=10{,}5-\sqrt{10{,}5^2-1{,}5}', r'\phantom{t}=10{,}5-\sqrt{108{,}75}', r'\phantom{t}\approx0{,}07167'),
               p('Den andra roten, ungefär 20,9, är orimlig.')),
            li('Det minsta t-värdet avgör', p('Med t = 0,0717 cm kan arean bli för stor. Det är alltså fallet med '
                                             'båda sidorna för långa som styr.'))]
    t = bt(g, (r'Båda längdmåtten får i verkligheten avvika högst \(\pm t\) cm från sina målvärden.',
               r'Varje sida får vara högst \(t\) cm för lång eller för kort.'),
           (r'Bestäm det största möjliga värdet på \(t\). Motivera vilket extremfall som styr.',
            r'Hur stort får \(t\) vara som mest? Motivera vilket fall som avgör.'))
    return dict(enkel(steg, 't får vara högst ungefär 0,0712 cm, alltså cirka 0,7 mm. Fallet där båda sidorna är '
                            'för långa avgör.'), t=t)


def u_7_135(g):
    har(g, r'En massa mäts till \(2{,}40\pm0{,}05\) kg.')
    a = [li('Paketet kan väga 0,05 kg mindre eller mer', mt(r'2{,}40-0{,}05=2{,}35'), mt(r'2{,}40+0{,}05=2{,}45'))]
    b = [li('Intervallet är två felmarginaler brett', mt(r'2\cdot0{,}05=0{,}10\text{ kg}'),
            p('Kontroll: 2,45 − 2,35 = 0,10.'))]
    return flerdel([('Mellan vilka värden ligger paketets verkliga vikt?', a, '2,35–2,45 kg',
                     'Hur mycket mindre och hur mycket mer än 2,40 kg kan paketet väga?', ''),
                    ('Hur stor är skillnaden mellan den största och den minsta möjliga vikten?', b, '0,10 kg',
                     'Skillnaden är två felmarginaler, inte en.', '')],
                   intro=r'Ett paket vägs på posten till \(2{,}40\pm0{,}05\) kg.')


def u_7_136(g):
    har(g, 'En stålbalk mäts till 125,0 cm med mätosäkerheten ±0,5 cm.')
    a = [li('Balken kan vara 0,5 cm kortare eller längre', mt(r'125{,}0-0{,}5=124{,}5'), mt(r'125{,}0+0{,}5=125{,}5'))]
    b = [li('Kortast: båda balkarna så korta som möjligt', mt(r'124{,}5+124{,}5=249{,}0\text{ cm}')),
         li('Längst: båda balkarna så långa som möjligt', mt(r'125{,}5+125{,}5=251{,}0\text{ cm}'))]
    c = [li('I värsta fall är båda balkarna fel åt samma håll', mt(r'0{,}5+0{,}5=1{,}0\text{ cm}'),
            p(r'Totallängden kan skrivas \(250{,}0\pm1{,}0\) cm.'))]
    return flerdel([('Vilken är den minsta och den största möjliga längden?', a, '124,5 cm och 125,5 cm.',
                     'Balken kan vara upp till 0,5 cm kortare eller längre än 125,0 cm.', ''),
                    ('Två sådana balkar läggs i rad. Vilken är den minsta och den största möjliga totallängden?',
                     b, '249,0 cm och 251,0 cm.',
                     'Den kortaste totallängden får du när båda balkarna är så korta som möjligt.', ''),
                    (r'Skriv totallängden som \(250{,}0\pm d\) cm. Hur stort är \(d\)?', c, 'd = 1,0 cm.',
                     'Hur mycket kan totallängden som mest avvika från 250,0 cm?', '')],
                   intro='En stålbalk mäts till 125,0 cm med osäkerheten ±0,5 cm.')


def u_7_137(g):
    har(g, 'En längd anges som 12,5 ± 0,2 cm.')
    steg = [li('Pennans längd ligger mellan 12,5 − 0,2 och 12,5 + 0,2 cm', mt(r'12{,}3\text{ till }12{,}7\text{ cm}')),
            li('Jämför med 12,8 cm', p('12,8 cm är längre än den övre gränsen 12,7 cm.'))]
    return enkel(steg, 'Nej, 12,8 cm ligger utanför intervallet.',
                 t='En penna mäts till 12,5 ± 0,2 cm. Kan pennan i själva verket vara 12,8 cm lång?')


def u_7_138(g):
    har(g, 'Tre delar ska tillsammans bli 500,0 mm.')
    steg = [li('C:s längd = hela längden minus A och B', mt(r'500{,}0-180{,}0-145{,}0=175{,}0\text{ mm}')),
            li('A och B kan tillsammans vara fel med', mt(r'0{,}3+0{,}2=0{,}5\text{ mm}'),
               p('Det är hela den tillåtna felmarginalen ±0,5 mm.')),
            li('Det som blir kvar till C', mt(r'0{,}5-0{,}5=0\text{ mm}'),
               p('Om A och B båda är så långa som möjligt får C inte vara det minsta för lång. C måste alltså vara '
                 'exakt 175,0 mm, och det går inte att tillverka. Kravet på hela delen eller felmarginalerna för A '
                 'och B behöver ändras.'))]
    t = (r'<p>En maskindel består av tre delar A, B och C i rad. Hela maskindelen ska vara \(500{,}0\pm0{,}5\) mm '
         r'lång. Del A är \(180{,}0\pm0{,}3\) mm och del B är \(145{,}0\pm0{,}2\) mm.</p>'
         '<p>Hur lång ska del C vara, och hur stor felmarginal får C ha som mest för att hela maskindelen '
         'garanterat ska klara kravet?</p>')
    return dict(enkel(steg, 'C ska vara 175,0 mm, och felmarginalen får vara 0 mm.',
                      'Hur mycket av den tillåtna felmarginalen ±0,5 mm använder A och B redan tillsammans?'), t=t)


def u_7_139(g):
    har(g, r'En diameter mäts till \(50{,}0\pm0{,}3\) mm.')
    a = [li('Minsta värdet: dra bort 0,3 mm', mt(r'50{,}0-0{,}3=49{,}7\text{ mm}'))]
    b = [li('Största värdet: lägg till 0,3 mm', mt(r'50{,}0+0{,}3=50{,}3\text{ mm}'))]
    return flerdel([('', a, '49,7 mm', 'Diametern kan vara upp till 0,3 mm mindre än 50,0 mm.', ''),
                    ('', b, '50,3 mm', 'Diametern kan vara upp till 0,3 mm större än 50,0 mm.', '')],
                   g=g, byt=(('Minsta möjliga värde?', 'Vilket är det minsta värde diametern kan ha?'),
                             ('Största möjliga?', 'Vilket är det största värde diametern kan ha?'),
                             ('>49,7 mm<', '>?<'), ('>50,3 mm<', '>?<'),
                             ('aria-label="mätvärde 50,0 millimeter med felmarginal 0,3 millimeter"',
                              'aria-label="Tallinje med mätvärdet 50,0 mm i mitten och okända gränser åt båda '
                              'hållen"')))


def u_7_141(g):
    har(g, 'En bräda mäts till 2,40 m med osäkerheten ±0,01 m.')
    steg = [li('Brädan kan vara 1 cm kortare eller längre', mt(r'2{,}40-0{,}01=2{,}39'), mt(r'2{,}40+0{,}01=2{,}41'))]
    t = bt(g, ('aria-label="Tallinje där intervallet 2,39 till 2,41 m är markerat"',
               'aria-label="Tallinje med mätvärdet 2,40 m i mitten av ett osäkerhetsintervall vars gränser är '
               'okända"'),
           ('>2,39<', '>?<'), ('>2,41<', '>?<'))
    return dict(enkel(steg, '2,39–2,41 m'), t=t)


def u_7_140(g):
    har(g, r'En rektangel mäts till \(8{,}0\pm0{,}1\) cm × \(5{,}0\pm0{,}1\) cm.')
    steg = [li('De kortaste sidorna ger den minsta arean', mt(r'7{,}9\cdot4{,}9=38{,}71\text{ cm}^2')),
            li('De längsta sidorna ger den största arean', mt(r'8{,}1\cdot5{,}1=41{,}31\text{ cm}^2'))]
    return enkel(steg, 'Minst 38,71 cm² och störst 41,31 cm².',
                 t=r'Ett visitkort mäts till \(8{,}0\pm0{,}1\) cm × \(5{,}0\pm0{,}1\) cm. Bestäm den minsta och den '
                   r'största möjliga arean.')


def u_7_189(g):
    har(g, 'Ett mätvärde anges som 12,4 ± 0,2.')
    steg = [li('Största vikten: lägg till 0,2 kg', mt(r'12{,}4+0{,}2=12{,}6\text{ kg}'))]
    return enkel(steg, '12,6 kg', t='Ett barn vägs till 12,4 ± 0,2 kg. Hur mycket kan barnet väga som mest?',
                 **tal(12.6, 'kg'))


def u_7_190(g):
    har(g, 'Ett mätvärde anges som 8 ± 0,5.')
    steg = [li('Minsta volymen: dra bort 0,5 liter', mt(r'8-0{,}5=7{,}5\text{ liter}'))]
    return enkel(steg, '7,5 liter', t='En hink rymmer 8 ± 0,5 liter. Hur mycket rymmer hinken som minst?',
                 **tal(7.5, 'liter'))


def u_7_191(g):
    har(g, 'Ett mätvärde anges som 250 ± 5.')
    steg = [li('Största mängden enligt etiketten', mt(r'250+5=255\text{ ml}')),
            li('Jämför med 256 ml', p('256 ml är mer än 255 ml.'))]
    return enkel(steg, 'Nej, 256 ml ligger utanför intervallet 245–255 ml.',
                 t='Enligt etiketten innehåller en flaska 250 ± 5 ml saft. Kan flaskan innehålla 256 ml?',
                 alternativ=alt(('Ja', 'Flaskan innehåller 245–255 ml, så 256 ml ligger utanför.'), ('Nej', None)))


def u_7_192(g):
    har(g, 'Ett mätvärde anges som 3,75 ± 0,05.')
    steg = [li('Stegen kan vara 5 cm kortare eller längre', mt(r'3{,}75-0{,}05=3{,}70'), mt(r'3{,}75+0{,}05=3{,}80'))]
    return enkel(steg, '3,70 m och 3,80 m.',
                 t='En stege är 3,75 ± 0,05 m lång. Ange den minsta och den största möjliga längden.',
                 **flera([3.7, 3.8], ['m', 'm']))


def u_7_193(g):
    har(g, 'Ett mätintervall är 46–50.')
    steg = [li('Mittvärdet ligger mitt mellan gränserna', mt(r'm=\frac{46+50}{2}=48\text{ cm}')),
            li('d är avståndet från mittvärdet till en gräns', mt(r'd=50-48=2\text{ cm}'))]
    return enkel(steg, r'\(48\pm2\) cm',
                 t=r'Enligt rasstandarden ska en hundras ha mankhöjden 46–50 cm. Skriv intervallet på formen '
                   r'\(m\pm d\), där \(m\) är mittvärdet.',
                 **flera([48, 2], ['cm', 'cm']))


def u_7_442(g):
    har(g, 'Ett mått anges som 120 mm ± 0,5 mm. Vilket är det största tillåtna måttet?')
    steg = [li('Största tillåtna längd = 120 mm + 0,5 mm', mt(r'120+0{,}5=120{,}5\text{ mm}'))]
    return enkel(steg, '120,5 mm', 'Biten får avvika lika mycket uppåt som nedåt från 120 mm.',
                 t='En verkstad tillverkar metallbitar som enligt ritningen ska vara 120 mm ± 0,5 mm långa. Hur '
                   'lång får en bit vara som mest?')


def u_7_443(g):
    har(g, 'Ett mått anges som 120 mm ± 0,5 mm. Vilket är det minsta tillåtna måttet?')
    steg = [li('Minsta tillåtna diameter = 24 mm − 0,4 mm', mt(r'24-0{,}4=23{,}6\text{ mm}'))]
    return enkel(steg, '23,6 mm', 'Hålet får vara högst 0,4 mm mindre än 24 mm.',
                 t='Ett hål för ett dörrlås ska borras med diametern 24 mm ± 0,4 mm. Vilken är den minsta tillåtna '
                   'diametern?', **tal(23.6, 'mm'))


def u_7_444(g):
    har(g, 'En axel ska vara 25,00 mm ± 0,02 mm.')
    steg = [li('Största och minsta tillåtna mått', mt(r'25{,}00+0{,}02=25{,}02'), mt(r'25{,}00-0{,}02=24{,}98')),
            li('Toleransområdet är skillnaden mellan dem', mt(r'25{,}02-24{,}98=0{,}04\text{ mm}'))]
    return enkel(steg, '0,04 mm', 'Räkna ut det största och det minsta tillåtna måttet och ta skillnaden.')


def u_7_445(g):
    har(g, 'En längd mäts till 3,47 m men är egentligen 3,50 m.')
    steg = [li('Mätfelet = verkligt värde − uppmätt värde', mt(r'3{,}50-3{,}47=0{,}03\text{ m}')),
            li('Från meter till centimeter', mt(r'0{,}03\text{ m}=3\text{ cm}'))]
    return enkel(steg, '3 cm', 'Hur stor är skillnaden mellan det uppmätta och det verkliga värdet? Gör om till '
                               'centimeter.')


def u_7_446(g):
    har(g, 'En längd har avrundats till 4,6 m (närmaste decimeter).')
    steg = [li('Vilka längder avrundas till 4,6 m?', p('Alla längder från 4,55 m upp till 4,65 m avrundas till '
                                                       '4,6 m. Felet är alltså högst 0,05 m.')),
            li('Minsta möjliga längd', mt(r'4{,}6-0{,}05=4{,}55\text{ m}'))]
    return dict(enkel(steg, '4,55 m', 'Var går gränsen mellan längder som avrundas till 4,5 m och till 4,6 m?'),
                t=bt(g, (' Svara i meter.', '')))


def u_7_447(g):
    har(g, 'En våg visar 2,480 kg för en vikt som egentligen är 2,500 kg.')
    steg = [li('Vågen visar fel med', mt(r'2{,}500-2{,}480=0{,}020\text{ kg}')),
            li('Relativt fel = fel / verkligt värde', mt(r'\frac{0{,}020}{2{,}500}=0{,}008=0{,}8\,\%'))]
    return enkel(steg, '0,8 %', 'Räkna först ut hur många kilogram vågen visar fel. Jämför sedan med den verkliga '
                                'vikten.')


def u_7_449(g):
    har(g, 'En tillverkare accepterar skruvar som är 40 mm ± 0,3 mm.')
    steg = [li('Minsta tillåtna längd', mt(r'40-0{,}3=39{,}7\text{ mm}')),
            li('Hur mycket kortare är skruven?', mt(r'39{,}7-39{,}6=0{,}1\text{ mm}'))]
    return enkel(steg, '0,1 mm', 'Ta reda på den minsta tillåtna längden och jämför med 39,6 mm.')


def u_7_450(g):
    har(g, 'En detalj ska vara 50 mm ± 0,2 mm.')
    steg = [li('Tillåtna mått: från 50 − 0,2 till 50 + 0,2 mm', mt(r'49{,}8\text{ till }50{,}2\text{ mm}')),
            li('Jämför mätningarna', p('Bara 50,15 mm ligger inom intervallet. 49,75 mm är för litet, och 50,25 mm '
                                       'och 50,3 mm är för stora.'))]
    return enkel(steg, '50,15 mm')


# --- Absolut och relativt mätfel -----------------------------------------------------------------------------------

def u_7_17(g):
    har(g, 'Ett golv mäts till 4,0 m × 3,0 m.')
    steg = [li('a) Area = längd · bredd', mt(r'4{,}0\cdot3{,}0=12{,}0\text{ m}^2')),
            li('b) Minsta area: båda sidorna så korta som möjligt', mt(r'3{,}95\cdot2{,}95=11{,}6525\approx11{,}65\text{ m}^2')),
            li('b) Största area: båda sidorna så långa som möjligt', mt(r'4{,}05\cdot3{,}05=12{,}3525\approx12{,}35\text{ m}^2')),
            li('c) Avvikelsen från 12,0 m²', mt(r'12{,}35-12{,}0=0{,}35'), mt(r'12{,}0-11{,}65=0{,}35')),
            li('c) Avvikelsen i procent av arean', mt(r'\frac{0{,}35}{12{,}0}\approx0{,}029=2{,}9\,\%')),
            li('d) Längdernas relativa osäkerheter', mt(r'\frac{0{,}05}{4{,}0}=1{,}25\,\%'),
               mt(r'\frac{0{,}05}{3{,}0}\approx1{,}67\,\%')),
            li('d) I en produkt läggs de relativa felen ungefär ihop', mt(r'1{,}25\,\%+1{,}67\,\%\approx2{,}9\,\%'),
               p('Det stämmer med c). Alternativ A är rätt.'))]
    t = ('<p>Ett golv mäts till 4,0 m × 3,0 m. Båda måtten kan vara fel med högst 0,05 m.</p>'
         '<p>a) Beräkna golvets area med de uppmätta måtten.<br>b) Bestäm den minsta och den största möjliga '
         'arean.<br>c) Hur mycket kan arean som mest avvika från 12,0 m²? Hur många procent av 12,0 m² är '
         'det?<br>d) Varför blir arean relativt sett osäkrare än varje längdmått? Välj den bästa förklaringen.</p>'
         '<p>A. Båda längderna är osäkra, och i en produkt läggs deras relativa fel ungefär ihop.<br>'
         'B. Arean mäts i m², och därför fördubblas alltid alla mätfel exakt.<br>'
         'C. Bara den längsta sidan påverkar osäkerheten i arean.<br>'
         'D. Osäkerheten beror bara på hur många decimaler man skriver.</p>')
    return dict(enkel(steg, 'a) 12,0 m²  b) 11,65 m² och 12,35 m²  c) ungefär 0,35 m², alltså ungefär 2,9 %  d) A'),
                t=t)


def u_7_132(g):
    har(g, r'Två instrument ger mätvärdena \(50{,}0\pm0{,}2\) mm respektive \(8{,}0\pm0{,}1\) mm.')
    a = [li('Dela varje felmarginal med sitt eget mätvärde', mt(r'\text{Första: }\frac{0{,}2}{50{,}0}=0{,}004=0{,}4\,\%'),
            mt(r'\text{Andra: }\frac{0{,}1}{8{,}0}=0{,}0125=1{,}25\,\%'))]
    b = [li('Jämför de relativa felmarginalerna', p('0,4 % är mindre än 1,25 %. Skruven har den största '
                                                    'felmarginalen i millimeter, men i förhållande till sin längd '
                                                    'är felet minst.'))]
    return flerdel([('Hur stor är den relativa felmarginalen i procent för varje mätning?', a,
                     'Första 0,4 %, andra 1,25 %.', 'Dividera felmarginalen med mätvärdet och gör om till procent.',
                     '', {'svarEtiketter': ['Första (%)', 'Andra (%)']}),
                    ('Vilken mätning är mest noggrann relativt sett, den första eller den andra?', b,
                     'Den första mätningen (skruven).', 'Den mätning som har minst relativ felmarginal är mest '
                                                        'noggrann.',
                     '<p><em>De relativa felmarginalerna är 0,4 % respektive 1,25 %.</em></p>')],
                   intro=r'En skruv mäts till \(50{,}0\pm0{,}2\) mm (första mätningen) och en bricka till '
                         r'\(8{,}0\pm0{,}1\) mm (andra mätningen).')


def u_7_184(g):
    har(g, 'Ett värde mäts till 50 med en absolut felmarginal på ±1.')
    steg = [li('Relativ felmarginal = felmarginal / mätvärde', mt(r'\frac{1}{50}=0{,}02=2\,\%'))]
    # Med svarFormat procent godtog KG ”0,02 %”. Som tal med enheten % godtas 2, 2 % och 0,02 men inte 0,02 %.
    return enkel(steg, '2 %', t='En fisk mäts till 50 cm. Felmarginalen är ±1 cm. Hur stor är den relativa '
                                'felmarginalen i procent?', **tal(2, '%'))


def u_7_185(g):
    har(g, 'Mätning A är 50 ± 1 och mätning B är 200 ± 4.')
    steg = [li('Bordets relativa felmarginal', mt(r'\frac{2}{80}=0{,}025=2{,}5\,\%')),
            li('Rummets relativa felmarginal', mt(r'\frac{10}{400}=0{,}025=2{,}5\,\%')),
            li('Jämför', p('Felmarginalen är lika stor del av mätvärdet i båda fallen.'))]
    kom = 'Felet ska jämföras med mätvärdet: 2/80 = 2,5 % och 10/400 = 2,5 %.'
    return enkel(steg, 'De har samma relativa felmarginal, 2,5 %.',
                 t='Ett bord mäts till 80 ± 2 cm och ett rum till 400 ± 10 cm. Vilken mätning har minst relativ '
                   'felmarginal?',
                 alternativ=alt(('Bordet, eftersom 2 cm är mindre än 10 cm.', kom),
                                ('Rummet, eftersom 400 cm är mer än 80 cm.', kom),
                                ('De har samma relativa felmarginal, 2,5 %.', None),
                                ('Det går inte att jämföra ett bord med ett rum.',
                                 'En relativ felmarginal är en andel av mätvärdet, så den går att jämföra även för '
                                 'olika föremål.')))


def u_7_186(g):
    har(g, 'Ett värde är 80 och den relativa felmarginalen är 1 %.')
    steg = [li('1 % av 90 kg', mt(r'0{,}01\cdot90=0{,}9\text{ kg}'))]
    return enkel(steg, '0,9 kg', 'Räkna ut 1 % av det som vågen visar.',
                 t='En personvåg visar 90 kg. Vågen har en felmarginal på 1 %. Hur många kilogram kan visningen som '
                   'mest vara fel?', **tal(0.9, 'kg'))


def u_7_187(g):
    har(g, 'Ett mätvärde är 125. Den relativa felmarginalen får vara högst 2 %.')
    steg = [li('2 % av 125 g', mt(r'0{,}02\cdot125=2{,}5\text{ g}'),
               p('Vikten ska alltså ligga mellan 122,5 g och 127,5 g.'))]
    return enkel(steg, '2,5 g', 'Beräkna 2 % av 125 g.',
                 t='En laborant ska väga upp 125 g salt. Vikten får avvika högst 2 %. Hur många gram får vikten '
                   'avvika som mest?', **tal(2.5, 'g'))


def u_7_188(g):
    har(g, 'Ett mätvärde är 60 och den relativa felmarginalen är 0,5 %.')
    steg = [li('0,5 % av 40 liter', mt(r'0{,}005\cdot40=0{,}2\text{ liter}')),
            li('Dra bort och lägg till 0,2 liter', mt(r'40-0{,}2=39{,}8'), mt(r'40+0{,}2=40{,}2'))]
    return enkel(steg, '39,8–40,2 liter',
                 t='En bensinpump visar 40 liter. Pumpen får ha en felmarginal på 0,5 %. Mellan vilka värden ligger '
                   'den mängd bensin som verkligen har tankats?', **flera([39.8, 40.2], ['liter', 'liter']))


def u_7_448(g):
    har(g, 'Ett mått är 80 cm med felmarginalen 2 %.')
    steg = [li('2 % av 80 cm', mt(r'0{,}02\cdot80=1{,}6\text{ cm}'))]
    return enkel(steg, '1,6 cm', 'Felmarginalen i centimeter är 2 % av bredden.',
                 t='Enligt förpackningen är en gardin 80 cm bred med en felmarginal på 2 %. Hur många centimeter är '
                   'felmarginalen?')


def u_7_451(g):
    har(g, 'Vad är den bästa åtgärden för att minska slumpmässiga mätfel?')
    steg = [li('Slumpmässiga fel varierar åt båda hållen', p('Ibland blir tiden lite för lång och ibland lite för '
                                                             'kort.')),
            li('Medelvärdet jämnar ut felen', p('När du mäter flera gånger tar för långa och för korta tider delvis '
                                                'ut varandra i medelvärdet.'))]
    return enkel(steg, 'Mäta flera gånger och räkna medelvärdet.',
                 'Slumpmässiga fel blir ibland för stora och ibland för små. Hur kan de ta ut varandra?',
                 t='Du mäter hur lång tid det tar för en boll att rulla nerför en ramp. Tiden blir lite olika varje '
                   'gång. Vad är det bästa sättet att minska de slumpmässiga mätfelen?',
                 alternativ=alt(('Mäta i en annan enhet', 'Att mäta i sekunder i stället för minuter ändrar inte hur '
                                                          'mycket tiderna varierar.'),
                                ('Mäta bara en gång', 'En enda mätning kan råka bli för lång eller för kort utan att '
                                                      'det märks.'),
                                ('Mäta flera gånger och räkna medelvärdet', None),
                                ('Avrunda tiderna till hela sekunder', 'Avrundning gör resultatet mindre noggrant, '
                                                                       'inte mer.')))


def u_7_452(g):
    har(g, 'En tumstock är sliten så att de första 5 mm saknas.')
    steg = [li('Felet är lika stort och åt samma håll varje gång',
               p('Eftersom de första 5 mm saknas blir varje mätning 5 mm för lång.')),
            li('Ett sådant fel kallas systematiskt', p('Ett systematiskt fel försvinner inte om man mäter flera gånger, '
                                                       'men det går att rätta genom att dra bort 5 mm.'))]
    a = [dict(x) for x in g['alternativ']]
    for x in a:
        if x['txt'] == 'Inget fel':
            x['kommentar'] = 'Alla mätningar blir 5 mm för långa, så de är fel.'
    return enkel(steg, 'Systematiskt fel', 'Blir felet olika varje gång, eller lika stort och åt samma håll?',
                 alternativ=a)


def u_7_453(g):
    har(g, 'Två mätare anger 4,0 m respektive 4,00 m.')
    steg = [li('Antalet decimaler visar hur noggrant man har mätt', p('4,0 m är mätt till närmaste decimeter, alltså '
                                                                      '0,1 m.'),
               p('4,00 m är mätt till närmaste centimeter, alltså 0,01 m.')),
            li('Jämför', p('Centimeter är en finare indelning än decimeter.'))]
    return enkel(steg, '4,00 m anger en högre noggrannhet.',
                 'Vad betyder den sista decimalen i 4,00 m? Vilken enhet motsvarar den?',
                 t='Två personer mäter samma rum. Den ena skriver 4,0 m och den andra 4,00 m. Vilket påstående '
                   'stämmer?')


def u_7_533(g):
    har(g, 'En kvadratisk platta mäts till sidan 50 cm.')
    steg = [li('Om sidan i själva verket är 49,5 cm', mt(r'49{,}5^2=2\,450{,}25\text{ cm}^2')),
            li('Den beräknade arean', mt(r'50^2=2\,500\text{ cm}^2')),
            li('Jämför med den verkliga arean', mt(r'\frac{2\,500}{2\,450{,}25}\approx1{,}0203'),
               p('Den beräknade arean är alltså ungefär 2,0 % för stor.')),
            li('Felet på 1 % i sidan blir ungefär 2 % i arean',
               p(r'Sidan är fel med \(\frac{0{,}5}{50}=1\,\%\). Arean är sidan gånger sidan, så felet kommer med två '
                 'gånger.'))]
    return enkel(steg, 'Ungefär 2 %.', kgInstruktion=None)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
