"""AI kapitel 1 (köer och stackar, BFS, DFS): kortare uppgiftstexter (användarbeslut 2026-12-01).

Läraren: ”Uppgifterna har alldeles för mycket text. Skriv inte massor om köer eller stackar, eller om i vilken
ordning noderna tas, i varje uppgift. Det ska bara stå med där det faktiskt spelar roll för frågan.” Förebild: 1.92.
Tillägg: ”Riktningarna kan stå i kg-texten, och i facit i Uppgiftslabbet skrivs att vi utgår från en viss riktning,
så att eleverna förstår att det beror på hur algoritmen är programmerad. Så lite text i uppgifterna som möjligt.”
Flerval passar bäst i Kunskapsgymmet; i Uppgiftslabbet får det gärna vara öppna frågor.

Vad skriptet gör (bara kap 1):
1. Tar bort stycket ”Att fundera på …” (labyrintfokus) ur t och spelIntro. Svaret på jämförelsen står kvar i
   facit (jämförelsebild eller jämförelserad). ai_labyrintdidaktik.tillampning lägger inte längre in stycket.
2. Labyrinter: grannordningen ↑ → ↓ ← tas bort ur uppgiftstexten. Kunskapsgymmet får den först i varje delkorts
   kgInstruktion, och Uppgiftslabbets facit inleds med en rad om att ordningen beror på hur algoritmen är
   programmerad. Undantag där ordningen är själva frågan: 1.16, 1.18, 1.99 (och 1.105, där ordningen inte påverkar).
3. Flervalsalternativen (p.ul-alt) tas bort ur t, så att frågan blir öppen på papper. Facits A:–D:-kommentarer för
   den delen tas bort, och svarsrader med bara en bokstav skrivs ut. Kunskapsgymmets delkort behåller flervalet.
   Undantag: listor med påståenden (”Vilka av påståendena stämmer?”) och 1.15 c och 1.30 c, där en öppen fråga
   kan ha flera rätta svar.
4. Handskrivna kortningar per uppgift (E), i t, spelIntro och delkortens fraga (alla) eller bara i t (papper).

Körs om utan förändring (idempotent). Användning: python tools/ai-kap1-kortare-2026-12-01.py [--skriv]
"""
import json, re, sys, os

UL = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BANK = os.path.join(UL, "uppgifterai.js")

ORDNING = "↑ → ↓ ←"
KG_ORDNING = "Grannarna prövas i ordningen ↑ → ↓ ←."
FACIT_ORDNING = ('<p class="facit-forutsattning"><strong>Grannordning:</strong> Här prövas grannarna i ordningen '
                 '↑ → ↓ ← (upp, höger, ned, vänster). Ordningen bestäms av hur algoritmen är programmerad. '
                 'Med en annan ordning kan sökningen gå igenom rutorna i en annan ordning och hitta en annan väg.</p>')

TABELL = "Fyll i tabellen tills målet tas ut."  # tabellanvisningen står i tabellfrågan, inte i inledningen
INTRO_BFS = "Labyrinten söks igenom med BFS."
INTRO_DFS = "Labyrinten söks igenom med DFS."
# Byggkedjans varianter (ai_bankredigering.INTROS) och äldre formuleringar -> kort mening utan ordning
LABYRINT = [
    ("Utgå från start och spåra BFS genom gångarna. Pröva upp, höger, ned och vänster i den ordningen.", INTRO_BFS),
    ("Följ kön från den gröna startrutan. BFS prövar grannarna i ordningen ↑ → ↓ ←.", INTRO_BFS),
    ("Följ en gren i taget med DFS. Grannordningen är upp, höger, ned, vänster.", INTRO_DFS),
    ("Spåra DFS från start. Vid varje vägval prövas gångarna i ordningen ↑ → ↓ ←.", INTRO_DFS),
    (" med BFS (ordning ↑ → ↓ ←).", " med BFS."),
    (" med DFS (ordning ↑ → ↓ ←).", " med DFS."),
]
BEHALL_ORDNING = {"1.16", "1.18", "1.99"}
UTAN_ORDNING = {"1.105", "1.106"}  # öppet rutnät: ordningen påverkar inte svaren
BEHALL_ALT = {("1.15", "c"), ("1.30", "c")}

# E: id -> [(gammal, ny, omfång)], omfång "alla" = t, spelIntro och delkortens fraga; "t" = bara papperstexten
E = {
    "1.05": [("Trädet söks igenom med DFS (vänster gren först). Noderna sparas i en stack. I tabellen skrivs stacken "
              "med nästa nod som tas ut längst till höger.",
              "Trädet söks igenom med DFS (vänster gren först).", "alla"),
             (TABELL, TABELL + " Skriv stacken med nästa nod som tas ut längst till höger.", "alla")],
    "1.04": [(" I tabellen skrivs kön med nästa nod som tas ut längst till vänster.", "", "alla"),
             (TABELL, TABELL + " Skriv kön med nästa nod som tas ut längst till vänster.", "alla")],
    "1.08": [(INTRO_BFS + " Sökningen stannar när målrutan tas ut ur kön.",
              INTRO_BFS + " Sökningen stannar när målet tas ut ur kön.", "alla"),
             ("Vilka påståenden stämmer? Välj alla som stämmer.", "Vilka av påståendena stämmer?", "t")],
    "1.11": [("Vilka påståenden stämmer? Välj alla som stämmer.", "Vilka av påståendena stämmer?", "t")],
    "1.13": [(INTRO_BFS + " En ruta läggs in i kön när den upptäcks första gången. I tabellen skrivs kön med nästa "
              "ruta som tas ut längst till vänster.",
              INTRO_BFS, "alla"),
             (TABELL, TABELL + " Skriv kön med nästa ruta som tas ut längst till vänster.", "alla")],
    "1.14": [("Trädet söks igenom med BFS (vänster gren först). Kön skrivs med nästa nod som tas ut längst till "
              "vänster. Tabellen visar början av sökningen.",
              "Trädet söks igenom med BFS (vänster gren först). Tabellen visar början av sökningen, med nästa nod "
              "som tas ut längst till vänster.", "alla"),
             # Delkortet behåller ”S och A är redan uttagna.” (felrapport 1.14 b, 2026-11-12); papperet har tabellen.
             ("S och A är redan uttagna. I vilken ordning tas resten av noderna ut, fram till och med målet F?",
              "I vilken ordning tas resten av noderna ut, fram till och med målet F?", "t")],
    "1.16": [(INTRO_BFS + "</p>", INTRO_BFS + " Grannordningen är ↑ → ↓ ←.</p>", "alla")],
    "1.18": [("Labyrinten söks igenom med DFS två gånger, med olika grannordning. Grannordningen är den ordning som "
              "grannarna till en ruta prövas i. ↑ → ↓ ← betyder att rutan ovanför prövas först, sedan rutan till "
              "höger, rutan nedanför och sist rutan till vänster.",
              "Labyrinten söks igenom med DFS två gånger, med olika grannordning. Grannordningen är den ordning som "
              "grannarna till en ruta prövas i.", "alla"),
             ("Med ordningen ↑ → ↓ ← hittar DFS en väg med 8 steg, och med ordningen ↓ → ↑ ← en väg med 6 steg. "
              "Vilka påståenden stämmer? Välj alla som stämmer.", "Vilka av påståendena stämmer?", "t")],
    "1.22": [("Ali har skrivit kön i en tabell, med nästa nod som tas ut längst till vänster. Ali har gjort ett fel.",
              "Ali har skrivit kön i tabellen, med nästa nod som tas ut längst till vänster, men har gjort ett fel.",
              "alla")],
    "1.23": [("Grafen söks igenom med BFS. En nods grannar läggs in i bokstavsordning. En nod",
              "Grafen söks igenom med BFS (grannar i bokstavsordning). En nod", "alla"),
             (" I tabellen står nästa nod som tas ut längst till vänster.", "", "alla"),
             (TABELL, TABELL + " Skriv kön med nästa nod som tas ut längst till vänster.", "alla")],
    "1.25": [("Vilka rutor läggs in i kön när start tas ut? Skriv dem i den ordning de läggs in.",
              "I vilken ordning läggs rutorna in i kön när start tas ut?", "alla")],
    "1.29": [("Trädet söks igenom med DFS (vänster gren först). Noderna sparas i en stack, och barnen läggs in så att "
              "det vänstra barnet hamnar överst. I tabellen står den översta noden längst till höger.",
              "Trädet söks igenom med DFS (vänster gren först).", "alla"),
             (TABELL, TABELL + " Skriv stacken med den översta noden längst till höger.", "alla")],
    "1.36": [("Trädet söks igenom med DFS (vänster gren först). Noderna sparas i en stack, och barnen läggs in så att "
              "det vänstra barnet hamnar överst.",
              "Trädet söks igenom med DFS och en stack (vänster gren först).", "alla")],
    "1.45": [("En skrivare skriver ut dokument i den ordning de skickas. Dokumenten väntar i en FIFO-kö.",
              "Dokumenten till en skrivare väntar i en FIFO-kö.", "alla")],
    "1.47": [("Trädet söks igenom med DFS (vänster gren först). Noderna sparas i en stack, och barnen läggs in så att "
              "det vänstra barnet hamnar överst.",
              "Trädet söks igenom med DFS och en stack (vänster gren först).", "alla")],
    "1.54": [("Trädet söks igenom med DFS, men här undersöks den högra grenen först.",
              "Trädet söks igenom med DFS (höger gren först).", "alla")],
    "1.55": [("Vilken datastruktur använder BFS för att hålla reda på rutorna som ska undersökas?",
              "Vilken datastruktur använder BFS?", "alla"),
             ("Varje steg kostar lika mycket. Vad gäller för vägen som BFS hittar?",
              "Vad gäller för vägen som BFS hittar?", "alla")],
    "1.58": [("Vilket par består av två oinformerade sökningar?",
              "Vilka av sökningarna BFS, DFS, girig bäst först och A* är oinformerade?", "t")],
    "1.60": [("Grannordningen är den ordning som grannarna till en ruta prövas i. ↑ → ↓ ← betyder att rutan ovanför "
              "prövas först, sedan rutan till höger, rutan nedanför och sist rutan till vänster.",
              "Grannordningen är den ordning som grannarna till en ruta prövas i. ↑ → ↓ ← betyder upp, höger, ned, "
              "vänster.", "alla"),
             ("Kan grannordningen, till exempel ↑ → ↓ ← eller ↓ → ↑ ←, ändra vilken väg DFS hittar?",
              "Kan grannordningen ändra vilken väg DFS hittar?", "alla"),
             ("Varje steg kostar lika mycket. Kan grannordningen ändra hur många steg vägen som BFS hittar har?",
              "Kan grannordningen ändra hur många steg vägen som BFS hittar har?", "alla"),
             ("Kan grannordningen ändra vilken väg DFS hittar?</p>",
              "Kan grannordningen ändra vilken väg DFS hittar? Motivera.</p>", "t"),
             ("Kan grannordningen ändra hur många steg vägen som BFS hittar har?</p>",
              "Kan grannordningen ändra hur många steg vägen som BFS hittar har? Motivera.</p>", "t")],
    "1.66": [(" Nya noder läggs in längst bak i kön.", "", "alla")],
    "1.67": [("Grafen söks igenom med BFS. En nods grannar läggs in i bokstavsordning, och en nod som redan har lagts "
              "in i kön läggs inte in igen.",
              "Grafen söks igenom med BFS (grannar i bokstavsordning). En nod som redan har lagts in i kön läggs "
              "inte in igen.", "alla")],
    "1.68": [("Wilma åker från S till M och vill passera så få hållplatser som möjligt. Hon låter en app söka med BFS, "
              "där grannarna tas i bokstavsordning.",
              "Wilma ska åka från S till M och låter en app söka med BFS (grannar i bokstavsordning).", "alla"),
             ("Är vägen som BFS hittar då säkert den snabbaste?</p>",
              "Är vägen som BFS hittar då säkert den snabbaste? Motivera.</p>", "t")],
    "1.69": [("Trädet har två mål, P och Q. Sökningen stoppar när ett mål tas ut. Barnen tas från vänster till höger.",
              "Trädet har två mål, P och Q. Vänster gren undersöks först, och sökningen stoppar när ett mål hittas.", "alla"),
             ("Vilket mål hittar DFS (vänster gren först)?", "Vilket mål hittar DFS?", "alla")],
    "1.70": [("Varje nod är en mapp på en dator. Ett program letar efter en fil, som ligger i mappen G. Programmet "
              "söker med BFS och öppnar undermapparna från vänster till höger.",
              "Trädet visar mapparna på en dator. Ett program letar efter en fil i mappen G med BFS (vänster gren "
              "först).", "alla")],
    "1.72": [("Trädet söks igenom med DFS och en stack. En nods barn läggs på stacken så att det vänstra barnet hamnar "
              "överst. Nästa nod som tas ut är den översta.",
              "Trädet söks igenom med DFS och en stack (vänster gren först).", "alla")],
    "1.73": [("Grafen söks igenom med DFS. Grannarna tas i bokstavsordning, och en nod som redan har besökts besöks "
              "inte igen.", "Grafen söks igenom med DFS (grannar i bokstavsordning).", "alla")],
    "1.74": [("En robot planerar hur den ska ta sig ur ett rum. Varje nod i trädet är ett läge, och barnen är lägen den "
              "kan nå därifrån. Roboten söker med DFS och prövar barnen från vänster till höger.",
              "Trädet visar vilka lägen en robot kan nå när den ska ta sig ur ett rum. Roboten söker med DFS "
              "(vänster gren först).", "alla")],
    "1.75": [("Trädet söks igenom en gång med DFS och en gång med BFS. Barnen tas från vänster till höger.",
              "Trädet söks igenom med DFS och med BFS (vänster gren först).", "alla")],
    "1.77": [(" Bilden visar kön just nu, med den nod som tas ut först längst till vänster.", " Bilden visar kön just nu.",
              "alla")],
    "1.79": [(" Bilden visar kön just nu, med den nod som tas ut först längst till vänster.", " Bilden visar kön just nu.",
              "alla")],
    "1.81": [(" Bilden visar kön just nu, med den nod som tas ut först längst till vänster.", " Bilden visar kön just nu.",
              "alla")],
    "1.97": [("Noderna A, B, C och D ska läggas in i en stack i just den ordningen: först A, sedan B, C och D.",
              "Noderna A, B, C och D läggs in i en stack i den ordningen.", "alla"),
             ("Kan stacken ge uttagsordningen B, A, D, C?</p>", "Kan stacken ge uttagsordningen B, A, D, C? Motivera.</p>",
              "t"),
             ("Kan stacken ge uttagsordningen C, A, B, D?</p>", "Kan stacken ge uttagsordningen C, A, B, D? Motivera.</p>",
              "t")],
    "1.98": [(" Ordningen som noderna tas ut i skiljer sig mellan sökningarna.", "", "alla"),
             ("Den tredje sökningen tar ut noderna i ordningen S, B, F. Vad gäller för den sökningen?",
              "Den tredje sökningen tar ut noderna i ordningen S, B, F. Vilken datastruktur användes, och vilket barn "
              "undersöktes först?", "t")],
    "1.99": [("Labyrinten söks igenom med DFS två gånger, med två olika grannordningar. Grannordningen är den ordning "
              "som grannarna till en ruta prövas i. ↑ → ↓ ← betyder att rutan ovanför prövas först, sedan rutan till "
              "höger, rutan nedanför och sist rutan till vänster.",
              "Labyrinten söks igenom med DFS två gånger, med olika grannordning. Grannordningen är den ordning som "
              "grannarna till en ruta prövas i.", "alla"),
             ("Vilket påstående stämmer för alla labyrinter, inte bara den här?",
              "Vad gäller i alla labyrinter, inte bara den här, för vägarna som DFS och BFS hittar? Motivera.", "t")],
    "1.104": [(INTRO_BFS + " Det kostar 3 att gå in i en lerruta och 1 att gå in i en vit ruta eller målet. Startrutan "
               "kostar inget. BFS bryr sig inte om kostnaden, bara om antalet steg.",
               INTRO_BFS + " Det kostar 3 att gå in i en lerruta och 1 att gå in i en vit ruta eller målet.", "alla"),
              ("Vilket påstående om BFS stämmer i alla labyrinter, inte bara den här?",
               "Hittar BFS alltid den billigaste vägen? Motivera.", "t")],
    "1.105": [("Rutnätet saknar väggar. Start ligger i ett hörn och målet i det motsatta hörnet. Rutnätet söks igenom "
               "med BFS.", "Rutnätet saknar väggar och söks igenom med BFS.", "alla"),
              ("Vilken formel ger antalet rutor som BFS tar ut i ett öppet rutnät med R rader och C kolumner, när "
               "start och mål ligger i motsatta hörn?",
               "Hur många rutor tar BFS ut i ett öppet rutnät med R rader och C kolumner, när start och mål ligger i "
               "motsatta hörn?", "t")],
    "1.106": [(" BFS startar i det övre vänstra hörnet och tar ut rutorna i ordning efter avstånd från start.",
               " BFS startar i det övre vänstra hörnet.", "alla")],
    "1.107": [("Ett socialt nätverk lagrar vilka som är vänner. Varje nod är en person: A = Alva, B = Bo, C = Cleo, "
               "D = Dani, E = Elis, F = Fia, G = Gus, H = Hugo, I = Isa, J = Jon. En kant betyder att två personer är "
               "vänner.</p><p>Nätverket föreslår ”personer du kanske känner” för Alva: personer som är vänners vänner, "
               "alltså två steg bort. Det använder BFS från Alva, och grannar tas i bokstavsordning.",
               "Grafen visar vilka som är vänner i ett socialt nätverk. Alva är A och Bo är B. Nätverket föreslår "
               "vänners vänner, alltså personer två steg bort, och söker med BFS (grannar i bokstavsordning).",
               "alla"),
              ("Vilka personer ligger exakt två steg från Alva och föreslås därför för henne?",
               "Vilka personer föreslås för Alva?", "alla")],
    "1.108": [("Planritningen är förenklad till ett träd: varje nod är ett rum och varje kant en dörr. Det finns "
               "överlevande i två rum, F och G. Roboten stannar när den hittar en överlevande. Dörrarna prövas från "
               "vänster till höger.",
               "Trädet visar rummen, och det finns överlevande i rummen F och G. Roboten stannar när den hittar en "
               "överlevande och prövar dörrarna från vänster till höger.", "alla"),
              ("Roboten söker i stället med DFS. Hur många rum undersöker den, inklusive entrén och rummet med den "
               "överlevande?", "Roboten söker i stället med DFS. Hur många rum undersöker den då?", "t"),
              ("Roboten ska hitta den överlevande som är närmast entrén, så att räddarna snabbt kommer fram. Vilken "
               "sökning passar bäst, och varför?",
               "Roboten ska hitta den överlevande som är närmast entrén. Vilken sökning passar bäst? Motivera.",
               "alla")],
}
# 1.83–1.90: sammanhang och sökmening i ett stycke; jämförelsefrågan utan överflödigt förbehåll
for id_, ctx, alg in [("1.83", "En robotdammsugare letar efter sin laddstation.", "BFS"),
                      ("1.84", "En mus letar efter osten i en labyrint.", "BFS"),
                      ("1.85", "En leveransrobot ska hitta fram till en hylla i ett lager.", "BFS"),
                      ("1.86", "En figur i ett datorspel ska ta sig till utgången.", "BFS"),
                      ("1.87", "En räddningsrobot söker igenom ett rasat hus.", "DFS"),
                      ("1.88", "En gräsklipparrobot ska tillbaka till sin station.", "DFS"),
                      ("1.89", "En drönare flyger mellan hyllorna i ett lager.", "DFS"),
                      ("1.90", "En spelfigur letar efter en skattkista.", "DFS")]:
    E[id_] = [(f"{ctx}</p><p>Labyrinten söks igenom med {alg}.", f"{ctx} Den söker med {alg}.", "alla")]
    if id_ in ("1.83", "1.84", "1.87", "1.88"):
        E[id_].append(("Hur stor är skillnaden mellan antalet rutor som BFS och DFS undersöker fram till mål? Räkna "
                       "med start och mål.",
                       "Hur stor är skillnaden mellan antalet rutor som BFS och DFS undersöker fram till målet?", "alla"))
    else:
        E[id_].append(("Hur många fler steg har vägen som DFS hittar än en kortaste väg med BFS?",
                       "Hur många fler steg har vägen som DFS hittar än vägen som BFS hittar?", "alla"))
for id_ in ("1.100", "1.101", "1.102", "1.103"):
    E[id_] = [(r"RE:Start ligger i [A-E]\d\. ", "", "alla")]

# Svarsrader som bara var en bokstav i huvudfacit
SVAR = {
    ("1.13", "c"): "B3 tas ut före C2, så B3 lägger in C3 i kön först.",
    ("1.23", "c"): "Annars läggs samma nod in flera gånger, och sökningen kan gå runt i slingan.",
}


def ers(s, a, b):
    if a.startswith("RE:"):
        return re.sub(a[3:], b, s)
    return s.replace(a, b)


def finns(s, a):
    if a.startswith("RE:"):
        return re.search(a[3:], s) is not None
    return a in s


def bearbeta(u, logg):
    id_ = u["id"]
    t0, i0 = u["t"], u["spelIntro"]
    t, intro = t0, i0
    # 1. Att fundera på
    t = re.sub(r'<p class="labyrintfokus">.*?</p>', "", t)
    intro = re.sub(r'<p class="labyrintfokus">.*?</p>', "", intro)
    # 2. labyrintmeningar
    labyrint = "Labyrint med" in i0 or "Rutnät" in i0
    ordning_bort = False
    for a, b in LABYRINT:
        if a in t or a in intro:
            t, intro = t.replace(a, b), intro.replace(a, b)
            ordning_bort = labyrint
    if id_ in UTAN_ORDNING or id_ in BEHALL_ORDNING:
        ordning_bort = False
    # Redan bearbetad: facitraden finns
    if FACIT_ORDNING in u["s"]:
        ordning_bort = True
    # 4. handskrivna kortningar
    for a, b, omf in E.get(id_, []):
        if not a.startswith("RE:") and a in b and b in t:
            continue  # tillägg som redan är gjort (omkörning)
        traff =finns(t, a) or finns(intro, a) or any(finns(d["fraga"], a) for d in u["spelDelar"])
        if not traff:
            klar = a.startswith("RE:") or not b or b in t or b in intro
            if not klar:
                raise ValueError(f"{id_}: hittade inte «{a[:60]}»")
            continue
        t = ers(t, a, b)
        if omf == "alla":
            intro = ers(intro, a, b)
            for d in u["spelDelar"]:
                d["fraga"] = ers(d["fraga"], a, b)
    # 3. flerval bort ur t (per del)
    s = u["s"]
    delar = re.split(r'(<p>[a-e]\) )', t)
    ny_t = delar[0]
    for k in range(1, len(delar), 2):
        et = delar[k][3]
        kropp = delar[k + 1]
        if "ul-alt" in kropp and "påståendena" not in kropp and (id_, et) not in BEHALL_ALT:
            kropp = re.sub(r'<p class="ul-alt">.*?</p>', "", kropp)
            # facit för samma del: ta bort A:–D:-kommentarer
            m = re.search(r'(<span class="facit-mark">' + et + r'\)</span>)(.*?)(?=<span class="facit-mark">|$)', s, re.S)
            assert m, (id_, et)
            fdel = re.sub(r'<ul><li><strong>[A-D]:</strong>.*?</ul>', "", m.group(2), flags=re.S)
            if (id_, et) in SVAR:
                fdel = re.sub(r'(<p class="facit-svar"><strong>Svar:</strong> )[A-D]\.(</p>)',
                              lambda x: x.group(1) + SVAR[(id_, et)] + x.group(2), fdel)
            assert not re.search(r'Svar:</strong> [A-D]\.</p>', fdel), (id_, et)
            s = s[:m.start(2)] + fdel + s[m.end(2):]
        ny_t += delar[k] + kropp
    t = ny_t
    # Delkortens facit får inte heller svara med en bokstav (alternativen blandas i Kunskapsgymmet)
    for d in u["spelDelar"]:
        if isinstance(d.get("rättSvar"), list) and re.search(r'Svar:</strong> [A-D] och [A-D]\.</p>', d["s"]):
            txt = " och ".join("”" + x.rstrip(".") + "”" for x in d["rättSvar"])
            d["s"] = re.sub(r'(Svar:</strong> )[A-D] och [A-D]\.(</p>)', lambda x: x.group(1) + txt + "." + x.group(2), d["s"])
        if (id_, d.get("etikett")) in SVAR:
            d["s"] = re.sub(r'(<p class="facit-svar"><strong>Svar:</strong> )[A-D]\.(</p>)',
                            lambda x: x.group(1) + SVAR[(id_, d["etikett"])] + x.group(2), d["s"])
    # 2b. grannordningen: Kunskapsgymmets delkort och Uppgiftslabbets facit
    if ordning_bort:
        assert ORDNING not in re.sub(r"<svg.*?</svg>", "", t, flags=re.S) or id_ in BEHALL_ORDNING, id_
        if FACIT_ORDNING not in s:
            pos = s.index('<div class="facit-del">')
            s = s[:pos] + FACIT_ORDNING + s[pos:]
        for d in u["spelDelar"]:
            kg = d.get("kgInstruktion") or ""
            if KG_ORDNING not in kg:
                d["kgInstruktion"] = (KG_ORDNING + " " + kg).strip()
    if t != t0 or intro != i0 or s != u["s"]:
        logg.append(id_)
    assert intro in t, id_
    assert "labyrintfokus" not in t
    u["t"], u["spelIntro"], u["s"] = t, intro, s


def main():
    skriv = "--skriv" in sys.argv
    src = open(BANK, encoding="utf-8", newline="").read()
    i, j = src.index("["), src.rstrip().rstrip(";").rindex("]") + 1
    bank = json.loads(src[i:j])
    fore = json.dumps(bank, ensure_ascii=False)
    logg = []
    for u in bank:
        if u["id"].startswith("1."):  # id-prefixet är det gamla kapitlet (kap är 2 sedan 2026-12-01)
            bearbeta(u, logg)
    print(len(logg), "uppgifter ändrade")
    if skriv and json.dumps(bank, ensure_ascii=False) != fore:
        nl = "\r\n" if "\r\n" in src else "\n"
        ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2).replace("\n", nl) + src[j:]
        open(BANK, "w", encoding="utf-8", newline="").write(ut)
        print("skrivet")


if __name__ == "__main__":
    main()
