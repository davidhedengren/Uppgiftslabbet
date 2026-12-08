"""Fy1, Strålning i medicin (medicinska_metoder). Tio uppgifter, fem på nivå 1 och fem på nivå 2 (2026-12-08).

Läraren vill inte ha nivå 3 i området, så alla nya kort är på nivå 1–2. Området hade 32 kort på nivå 1–2, de flesta om
halveringstid och dos. Här finns en röntgenbild av en arm med metallplatta, blyförkläde, kontrastmedel, en tabell över
teknetium-99m, en CT jämförd med bakgrundsstrålningen, personaldosimeter mot gränsvärdet, ekvivalent dos från gamma,
gammakamerans kollimator, avståndet till röntgenröret och vilka undersökningar som använder joniserande strålning.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'medicinska_metoder'
VARDESIFFROR = 2
FAM = 'Strålning i medicin'
GRA = '#4a5b6a'
GRON = '#2f7d4a'


def pil(p, q, farg=INK, w=2.2, spets=9):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def bokstav(x, y, b):
    return (f'<circle cx="{x}" cy="{y}" r="12" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
            + text(x, y + 5, b, 14, fill=INK, bold=True))


# ------------------------------------------------------------------ figurer
def fig_rontgen():
    ut = (f'<rect x="40" y="14" width="250" height="222" rx="4" fill="#15191e"/>'
          # underarmen (mjukdelar)
          + f'<path d="M95 14 C 80 90 82 160 96 236 L 236 236 C 250 160 248 90 232 14 Z" fill="#6d747c"/>'
          # två ben
          + f'<path d="M122 14 C 116 90 118 160 126 236 L 150 236 C 144 160 142 90 146 14 Z" fill="#c9cdd2"/>'
          + f'<path d="M182 14 C 178 90 180 160 186 236 L 210 236 C 206 160 204 90 206 14 Z" fill="#c9cdd2"/>'
          # metallplatta med skruvar på det ena benet
          + f'<rect x="140" y="92" width="12" height="78" rx="3" fill="#ffffff"/>')
    for y in (102, 131, 160):
        ut += f'<rect x="128" y="{y - 2}" width="26" height="4" fill="#ffffff"/>'
    for (x0, y0), (bx, by), b in (((272, 50), (322, 50), 'A'), ((226, 200), (322, 200), 'B'),
                                  ((196, 70), (322, 100), 'C'), ((146, 150), (322, 150), 'D')):
        ut += (linje((x0, y0), (bx - 12, by), '#f2b33d', 1.4)
               + f'<circle cx="{x0}" cy="{y0}" r="3.5" fill="#f2b33d"/>' + bokstav(bx, by, b))
    return svg(360, 250, 'En röntgenbild av en underarm. A är luften bredvid armen och är svart. B är mjukdelar och är grå. '
               'C är ett ben och är ljusgrått. D är en metallplatta med skruvar och är vit.', ut)


def fig_kamera():
    ut = (f'<rect x="90" y="18" width="240" height="30" rx="4" fill="#d6e4f5" stroke="{INK}" stroke-width="1.6"/>'
          + text(210, 38, 'detektor', 13, fill=INK, bold=True)
          + f'<rect x="90" y="52" width="240" height="34" fill="#7d858e" stroke="{INK}" stroke-width="1.4"/>')
    for x in range(102, 330, 16):
        ut += f'<rect x="{x - 3}" y="52" width="6" height="34" fill="#fff"/>'
    ut += (linje((330, 69), (352, 69), GRA, 1) + text(356, 63, 'bly med', 12, 'start', GRA, True)
           + text(356, 81, 'raka hål', 12, 'start', GRA, True)
           # patienten och sköldkörteln
           + f'<ellipse cx="210" cy="190" rx="150" ry="34" fill="#f3d9c4" stroke="{INK}" stroke-width="1.6"/>'
           + f'<circle cx="214" cy="172" r="9" fill="{ROD}" stroke="{INK}" stroke-width="1.2"/>'
           + linje((223, 176), (300, 220), GRA, 1) + text(304, 236, 'spårämne i sköldkörteln', 12, 'middle', GRA, True))
    for x2, y2 in ((214, 92), (150, 92), (290, 92), (100, 120), (330, 130)):
        ut += pil((214, 162), (x2, y2), GRON, 1.6, 8)
    return svg(420, 250, 'En gammakamera ovanför en patient. Från spårämnet i sköldkörteln går gammastrålning åt alla håll. '
               'Mellan patienten och detektorn sitter en blyplatta med raka hål.', ut)


def fig_avstand():
    ut = (f'<rect x="20" y="70" width="60" height="44" rx="6" fill="#d6dbe0" stroke="{INK}" stroke-width="1.6"/>'
          + text(50, 60, 'röntgenrör', 12, fill=INK, bold=True)
          + linje((50, 150), (380, 150), GRA, 1.4))
    for x, s in ((50, '0'), (160, '1,0 m'), (270, '2,0 m'), (380, '3,0 m')):
        ut += linje((x, 144), (x, 156), GRA, 1.4) + text(x, 174, s, 12, 'middle', GRA, True)
    for x, f in ((160, BLA), (380, ROD)):
        ut += (f'<circle cx="{x}" cy="78" r="10" fill="#fff" stroke="{f}" stroke-width="2.2"/>'
               + linje((x, 88), (x, 118), f, 2.6) + linje((x, 118), (x - 9, 140), f, 2.6) + linje((x, 118), (x + 9, 140), f, 2.6)
               + linje((x, 96), (x - 12, 110), f, 2.6) + linje((x, 96), (x + 12, 110), f, 2.6))
    return svg(420, 190, 'Ett röntgenrör och en person som först står 1,0 m från röret och sedan 3,0 m från röret.', ut)


TABELL = ('<table class="data"><tr><th>tid (h)</th><td>0</td><td>6</td><td>12</td><td>18</td></tr>'
          '<tr><th>aktivitet (MBq)</th><td>800</td><td>400</td><td>200</td><td>?</td></tr></table>')

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('röntgenbilden av en arm med metallplatta', FAM,
      '<p>Bilden är en röntgenbild av en underarm. Ett av benen har brutits och hålls ihop av en metallplatta.</p>{FIG}'
      '<p>I vilket område har mest röntgenstrålning gått igenom till detektorn?</p>',
      Alt([('Område A', True, 'A är luft. Nästan all strålning går igenom, och därför är området svart.'),
           ('Område B', False, 'Mjukdelarna absorberar en del strålning och blir grå.'),
           ('Område C', False, 'Benet absorberar mycket strålning och blir ljust.'),
           ('Område D', False, 'Metallen absorberar nästan all strålning. Där kommer minst strålning fram, och området blir vitt.')]),
      [S('Mörkt betyder mycket strålning', P('Detektorn blir svärtad där röntgenstrålning når fram. Ju mer strålning, desto mörkare.')),
       S('Jämför områdena', P('Luften (A) absorberar nästan ingenting och är svart. Mjukdelar (B) absorberar lite, ben (C) mer och metall (D) '
                              'nästan allt. Ordningen från mest till minst genomsläppt strålning är A, B, C, D.'))],
      'Område A, luften bredvid armen.', 'Vilken färg får detektorn där mycket strålning når fram?', 1,
      fig_rontgen(), raknare=False, formaga=('begrepp',)),
    U('blyförklädet hos tandläkaren', FAM,
      '<p>När tandläkaren ska ta en röntgenbild av dina tänder lägger hen ett tungt förkläde över din bröstkorg och mage. '
      'Förklädet innehåller bly. Varför?</p>',
      Alt([('Bly absorberar röntgenstrålning bra, så kroppen under förklädet får mindre strålning', True,
            'Bly har hög densitet och stort atomnummer och stoppar röntgenstrålning effektivt.'),
           ('Förklädet gör bilden skarpare', False, 'Förklädet ligger inte där bilden tas. Det skyddar resten av kroppen.'),
           ('Bly gör att röntgenstrålningen studsar tillbaka mot tänderna', False, 'Bly absorberar strålningen. Den reflekteras inte.'),
           ('Förklädet håller patienten still', False, 'Det är inte syftet. Förklädet är ett strålskydd.')]),
      [S('Skydda det som inte ska avbildas', P('Bara tänderna behöver strålning. Resten av kroppen ska få så liten dos som möjligt.')),
       S('Bly är ett bra strålskydd', P('Röntgenstrålning absorberas bäst av material med tunga atomer och hög densitet. Ett tunt lager '
                                        'bly stoppar största delen av den strålning som sprids mot kroppen.'))],
      'Bly absorberar röntgenstrålning, så kroppen under förklädet får mindre strålning.', 'Vad händer med röntgenstrålning som träffar bly?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('aktiviteten i en tabell för teknetium', FAM,
      '<p>Tabellen visar aktiviteten hos ett spårämne med teknetium-99m.</p>' + TABELL
      + '<p>Hur stor är aktiviteten efter 18 h?</p>',
      Num(100, 'MBq', 1),
      [givet('Aktiviteten är 800, 400 och 200 MBq efter 0, 6 och 12 h. Sökt: aktiviteten efter 18 h.'),
       S('Halveringstiden ur tabellen', P('Aktiviteten halveras var sjätte timme, så halveringstiden är 6 h.')),
       S('Halvera en gång till: \\(A=A_0\\cdot\\left(\\tfrac12\\right)^{t/T_{1/2}}\\)', M('A=800\\cdot\\left(\\tfrac12\\right)^{18/6}=\\dfrac{800}{8}=100\\ \\text{MBq}'))],
      'Aktiviteten är 100 MBq efter 18 h.', 'Hur ändras aktiviteten mellan två kolumner i tabellen?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('kontrastmedel vid röntgen av magen', FAM,
      '<p>Inför en röntgenundersökning av magsäcken får patienten dricka en vätska med bariumsulfat. Varför?</p>',
      Alt([('Barium absorberar röntgenstrålning bra, så magsäcken syns tydligt', True,
            'Där vätskan finns kommer mindre strålning fram, och magsäcken blir ljus på bilden.'),
           ('Barium sänder ut röntgenstrålning som detektorn fångar upp', False, 'Barium är inte radioaktivt. Det absorberar strålningen från röret.'),
           ('Vätskan bedövar magsäcken', False, 'Bariumsulfat är ett kontrastmedel, inte ett bedövningsmedel.'),
           ('Vätskan släpper igenom mer strålning så att bilden blir mörkare', False, 'Det är tvärtom. Barium absorberar mer än mjukdelarna.')]),
      [S('Mjukdelar syns dåligt', P('Magsäcken och omgivande vävnad absorberar ungefär lika mycket röntgenstrålning. Då blir det liten kontrast på bilden.')),
       S('Barium ger kontrast', P('Barium har tunga atomer och absorberar röntgenstrålning bra. När magsäcken är fylld med vätskan kommer mindre '
                                  'strålning igenom där, och magsäckens form syns ljus mot omgivningen.'))],
      'Barium absorberar röntgenstrålning bra, så magsäcken syns tydligt.', 'Varför syns skelettet men inte magsäcken på en vanlig röntgenbild?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('en datortomografi jämförd med bakgrundsstrålningen', FAM,
      '<p>Den naturliga bakgrundsstrålningen i Sverige ger en person ungefär 3 mSv per år, bland annat från radon. '
      'En datortomografi (CT) av buken ger ungefär 8 mSv.</p><p>Hur många års bakgrundsstrålning motsvarar en sådan undersökning?</p>',
      Num(8 / 3, 'år', 0.03),
      [givet('Bakgrund: 3 mSv per år. CT av buken: 8 mSv. Sökt: antal år \\(t\\).'),
       S('Tid: \\(t=\\dfrac{\\text{dos}}{\\text{dos per år}}\\)', M('t=\\dfrac{8\\ \\text{mSv}}{3\\ \\text{mSv/år}}\\approx2{,}7\\ \\text{år}')),
       S('Vad betyder det?', P('En CT ger ungefär lika stor dos som två till tre års naturlig strålning. Därför görs en CT bara när nyttan är stor.'))],
      'Det motsvarar ungefär 2,7 års bakgrundsstrålning.', 'Hur många gånger får 3 mSv plats i 8 mSv?', 1,
      None, formaga=('procedur',)),
    U('personaldosimetern mot gränsvärdet', FAM,
      '<p>En röntgensjuksköterska bär en dosimeter på arbetet. Dosimetern visar 0,15 mSv per månad. '
      'Gränsvärdet för personal är 20 mSv per år.</p><p>Hur många procent av gränsvärdet får sjuksköterskan på ett år?</p>',
      Num(0.15 * 12 / 20 * 100, '%', 0.1),
      [givet('Dos: 0,15 mSv per månad. Gränsvärde: 20 mSv per år. Sökt: årsdosen som andel av gränsvärdet.'),
       S('Årsdos: 12 månader', M('0{,}15\\ \\text{mSv}\\cdot12=1{,}8\\ \\text{mSv}')),
       S('Andel: \\(\\dfrac{\\text{delen}}{\\text{det hela}}\\)', M('\\dfrac{1{,}8\\ \\text{mSv}}{20\\ \\text{mSv}}=0{,}09=9\\ \\%'))],
      'Sjuksköterskan får 9 % av gränsvärdet.', 'Räkna först ut dosen för ett helt år.', 2,
      None, formaga=('procedur',)),
    U('ekvivalent dos från gammastrålning', FAM,
      '<p>Vid en undersökning absorberar en patients lever med massan 1,5 kg energin 0,060 J från gammastrålning. '
      'Hur stor ekvivalent dos får levern?</p>',
      Num(0.060 / 1.5 * 1000, 'mSv', 0.4),
      [givet('\\(m=1{,}5\\) kg, \\(E=0{,}060\\) J, viktningsfaktor för gamma \\(w=1\\). Sökt: ekvivalent dos \\(H\\).'),
       S('Absorberad dos: \\(D=\\dfrac{E}{m}\\)', M('D=\\dfrac{0{,}060\\ \\text{J}}{1{,}5\\ \\text{kg}}=0{,}040\\ \\text{Gy}')),
       S('Ekvivalent dos: \\(H=w\\cdot D\\)', P('För gammastrålning är viktningsfaktorn 1.'),
         M('H=1\\cdot0{,}040\\ \\text{Sv}=40\\ \\text{mSv}'))],
      'Levern får den ekvivalenta dosen 40 mSv.', 'Räkna först ut den absorberade dosen. Vilken viktningsfaktor har gammastrålning?', 2,
      None, formaga=('procedur',), kg='Viktningsfaktorn för gammastrålning är 1.'),
    U('gammakamerans blyplatta med hål', FAM,
      '<p>En patient har fått ett spårämne som samlas i sköldkörteln. En gammakamera ovanför patienten ska visa var spårämnet finns. '
      'Mellan patienten och detektorn sitter en blyplatta med raka hål.</p>{FIG}<p>Varför behövs blyplattan?</p>',
      Alt([('Den släpper bara igenom strålning som kommer rakt underifrån, så kameran ser varifrån strålningen kommer', True,
            'Snett infallande strålning stoppas av blyet. Varje punkt på detektorn tar emot strålning från punkten rakt under.'),
           ('Den förstärker gammastrålningen så att den syns bättre', False, 'Bly kan inte förstärka strålning. Det absorberar den.'),
           ('Den skyddar patienten mot strålningen', False, 'Plattan sitter ovanför patienten. Strålningen kommer inifrån patienten.'),
           ('Den gör om gammastrålningen till ljus', False, 'Det gör detektorns kristall, inte blyplattan.')]),
      [S('Utan plattan blir bilden suddig', P('Spårämnet sänder ut gammastrålning åt alla håll. Utan blyplatta träffas varje punkt på detektorn '
                                              'av strålning från många ställen i kroppen, och man kan inte se var den kom ifrån.')),
       S('Hålen väljer riktning', P('Bara strålning som går rakt genom ett hål når detektorn. Den kommer från punkten rakt under hålet. '
                                    'Då motsvarar varje punkt på detektorn en punkt i patienten, och sköldkörtelns form syns.'))],
      'Blyplattan släpper bara igenom strålning rakt underifrån, så kameran ser varifrån strålningen kommer.',
      'Följ de snedställda pilarna i figuren. Vad händer med dem i blyplattan?', 2,
      fig_kamera(), raknare=False, formaga=('begrepp', 'resonemang')),
    U('längre från röntgenröret', FAM,
      '<p>Strålningen från ett röntgenrör sprids ut åt alla håll. Dosraten avtar med kvadraten på avståndet till röret.</p>{FIG}'
      '<p>En person flyttar sig från 1,0 m till 3,0 m från röret. Hur många gånger mindre blir dosraten?</p>',
      Num(9, None, 0.05),
      [givet('Avståndet ökar från 1,0 m till 3,0 m. Dosraten avtar som \\(1/r^2\\). Sökt: hur många gånger mindre dosraten blir.'),
       S('Avståndslagen: \\(\\dfrac{D_1}{D_2}=\\left(\\dfrac{r_2}{r_1}\\right)^2\\)', M('\\dfrac{D_1}{D_2}=\\left(\\dfrac{3{,}0}{1{,}0}\\right)^2=9')),
       S('Avstånd är ett enkelt strålskydd', P('Tre gånger längre bort ger nio gånger lägre dosrat. Därför går personalen ut ur rummet '
                                               'eller ställer sig bakom en skärm när bilden tas.'))],
      'Dosraten blir 9 gånger mindre.', 'Hur många gånger större blir avståndet? Vad händer när du kvadrerar det?', 2,
      fig_avstand(), formaga=('procedur', 'begrepp')),
    U('undersökningar med joniserande strålning', FAM,
      '<p>På ett sjukhus görs undersökningar med röntgen, datortomografi (CT), magnetkamera (MR), ultraljud och PET. '
      'Vilka av dem ger patienten en dos joniserande strålning?</p>',
      Alt([('Röntgen, CT och PET', True, 'Röntgen och CT använder röntgenstrålning, och vid PET får patienten ett radioaktivt spårämne.'),
           ('Alla fem', False, 'MR använder magnetfält och radiovågor, och ultraljud är ljudvågor. Ingen av dem joniserar.'),
           ('Röntgen och CT', False, 'Vid PET får patienten ett radioaktivt spårämne. Det ger också en dos.'),
           ('Röntgen, CT, MR och PET', False, 'MR använder magnetfält och radiovågor, som inte joniserar.')]),
      [S('Joniserande strålning', P('Röntgenstrålning och strålning från radioaktiva ämnen har så hög energi att den kan slå loss elektroner från atomer.')),
       S('Gå igenom metoderna', P('Röntgen och CT använder röntgenstrålning. Vid PET sönderfaller ett radioaktivt spårämne i kroppen. '
                                  'MR använder ett starkt magnetfält och radiovågor, och ultraljud är ljudvågor. Varken MR eller ultraljud ger någon dos.'))],
      'Röntgen, CT och PET ger en dos joniserande strålning.', 'Vilka metoder använder röntgenstrålning eller radioaktiva ämnen?', 2,
      None, raknare=False, formaga=('begrepp',)),
]
