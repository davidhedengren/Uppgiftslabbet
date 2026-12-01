"""AI-banken, spelträd (minimax och alfa–beta, kap 3 i banken): kortare uppgiftstexter (användarbeslut 2026-12-01).

Samma språkförbättring som i kapitel 1 (tools/ai-kap1-kortare-2026-12-01.py, agent/AI_KAP1_KORTARE_2026-12-01.md):
användaren bad om den också för minimaxuppgifterna (som läraren kallar ”kapitel 2”). Skriv bara det som behövs för
frågan; flerval passar bäst i Kunskapsgymmet, och i Uppgiftslabbet får det gärna vara öppna frågor.

Vad skriptet gör (bara kap 3):
1. Byggkedjans instruktionsmeningar (ai_bankredigering.INTROS, två meningar per uppgift, till exempel ”Följ
   alfa–beta från vänster till höger. Håll reda på vilka slutlägen sökningen faktiskt behöver läsa.”) blir en kort
   mening som i förebilden 1.92: ”Spelträdet söks igenom med minimax.” respektive ”Spelträdet söks igenom med
   alfa–beta-beskärning (vänster gren först).” Varianterna är borttagna ur INTROS, så nivåskriptet lägger inte
   tillbaka dem. Sammanhangen (vem som är MAX och MIN, vem som börjar och vad talen betyder) står kvar enligt
   beslutet om spelträd 2026-11-23.
2. Flervalsalternativen (p.ul-alt) tas bort ur t, så att frågan blir öppen på papper. Facits A:–D:-kommentarer för
   den delen tas bort, och svarsrader med bara en bokstav skrivs ut. Kunskapsgymmets delkort behåller flervalet.
   Ja/nej-frågor får ”Motivera.” på papper. Delkort som svarade med en bokstav (3.10 b, 3.12 c, 3.21 c) får svaret
   utskrivet. Undantag: påståendelistan 3.14 b (A–D står kvar på papper).
   3.34 c och 3.59 b blir öppna; där beskärs bara ett löv, så svaret är entydigt.
3. Handskrivna kortningar (E) i 3.79 och 3.80, och 3.05 a omformulerad så att 3.04 och 3.05 inte får samma text.

Körs om utan förändring (idempotent). Användning: python tools/ai-speltrad-kortare-2026-12-01.py [--skriv]
Test: tools/ai-speltrad-kortare-2026-12-01.test.js.
"""
import json
import os
import re
import sys

UL = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BANK = os.path.join(UL, "uppgifterai.js")

MINIMAX = "Spelträdet söks igenom med minimax."
ALFABETA = "Spelträdet söks igenom med alfa–beta-beskärning (vänster gren först)."
# De varianter som ai_bankredigering.INTROS skrev in (till och med 2026-12-01)
VARIANTER = {
    "Utgå från slutlägena. Vilka värden förs upp genom trädet när båda spelarna använder minimax?": MINIMAX,
    "Analysera spelarnas val med minimax. Läs poängen i löven ur MAX:s perspektiv.": MINIMAX,
    "Börja i den nedersta förgreningen och arbeta mot roten med minimax.": MINIMAX,
    "Följ alfa–beta från vänster till höger. Håll reda på vilka slutlägen sökningen faktiskt behöver läsa.": ALFABETA,
    "Undersök den vänstra grenen först. Fortsätt genom trädet med alfa–beta-beskärning.": ALFABETA,
    "Gå igenom dragen från vänster till höger med alfa–beta. Använd gränserna från de drag som redan har prövats.":
        ALFABETA,
}
BEHALL_ALT = {("3.14", "b")}  # påståendelista: A–D står kvar på papper
MOTIVERA = {("3.54", "b"), ("3.56", "b"), ("3.57", "a"), ("3.57", "b"), ("3.58", "b"), ("3.66", "b"), ("3.67", "b"),
            ("3.68", "b"), ("3.69", "b"), ("3.70", "c"), ("3.73", "b"), ("3.73", "c"), ("3.74", "b"), ("3.74", "c"),
            ("3.75", "b"), ("3.75", "c"), ("3.80", "b")}
# E: id -> [(gammal, ny, omfång)], omfång "alla" = t, spelIntro och delkortens fraga; "t" = bara papperstexten
E = {
    # 3.04 och 3.05 har olika träd men fick samma text när varianterna försvann (validatorns EXACT_TEXT_DUPLICATE)
    "3.05": [("Bestäm rotens minimaxvärde.", "Vilket värde får roten?", "alla")],
    "3.14": [("Vilka påståenden om alfa–beta stämmer? Välj alla som stämmer.",
              "Vilka av påståendena om alfa–beta stämmer?", "t")],
    "3.79": [("En dator spelar luffarschack som X mot en människa som spelar O. Det är datorns tur. De tomma rutorna "
              "heter A, B och C. Datorn räknar igenom alla möjliga fortsättningar med minimax.",
              "En dator spelar X i luffarschack mot en människa som spelar O, och det är datorns tur. De tomma rutorna "
              "heter A, B och C. Datorn söker med minimax.", "alla")],
    "3.80": [("En schackdator har tidsgräns och måste välja drag snabbt. Den har tre drag att välja mellan: A slår "
              "ett torn, B flyttar kungen och C flyttar en bonde.",
              "En schackdator har tre drag: A slår ett torn, B flyttar kungen och C flyttar en bonde.", "alla")],
}


def bearbeta(u, logg):
    id_ = u["id"]
    t0, i0, s0 = u["t"], u["spelIntro"], u["s"]
    f0 = [d["fraga"] for d in u["spelDelar"]] + [d["s"] for d in u["spelDelar"]]
    t, intro, s = t0, i0, s0
    # 1. instruktionsmeningarna
    for a, b in VARIANTER.items():
        t, intro = t.replace(a, b), intro.replace(a, b)
        for d in u["spelDelar"]:
            d["fraga"] = d["fraga"].replace(a, b)
    # 3. handskrivna kortningar
    for a, b, omf in E.get(id_, []):
        if a not in t and a not in intro:
            assert b in t, f"{id_}: hittade inte «{a[:60]}»"
            continue
        t = t.replace(a, b)
        if omf == "alla":
            intro = intro.replace(a, b)
            for d in u["spelDelar"]:
                d["fraga"] = d["fraga"].replace(a, b)
    # 2. flerval bort ur t (per del), ”Motivera.” på ja/nej-frågor
    delar = re.split(r'(<p>[a-e]\) )', t)
    ny_t = delar[0]
    for k in range(1, len(delar), 2):
        et, kropp = delar[k][3], delar[k + 1]
        d = next(x for x in u["spelDelar"] if x["etikett"] == et)
        if "ul-alt" in kropp and (id_, et) not in BEHALL_ALT:
            kropp = re.sub(r'<p class="ul-alt">.*?</p>', "", kropp)
            m = re.search(r'(<span class="facit-mark">' + et + r'\)</span>)(.*?)(?=<span class="facit-mark">|$)', s, re.S)
            assert m, (id_, et)
            fdel = re.sub(r'<ul><li><strong>[A-D]:</strong>.*?</ul>', "", m.group(2), flags=re.S)
            ratt = [x["txt"] for x in d["alternativ"] if x["ratt"]]
            assert len(ratt) == 1, (id_, et)
            fdel = re.sub(r'(<p class="facit-svar"><strong>Svar:</strong> )[A-D]\.(</p>)',
                          lambda x: x.group(1) + ratt[0].rstrip(".") + "." + x.group(2), fdel)
            assert not re.search(r'Svar:</strong> [A-D]\.</p>', fdel), (id_, et)
            s = s[:m.start(2)] + fdel + s[m.end(2):]
        if (id_, et) in MOTIVERA and "Motivera." not in kropp:
            kropp = re.sub(r'\?</p>', "? Motivera.</p>", kropp, count=1)
            assert "Motivera." in kropp, (id_, et)
        ny_t += delar[k] + kropp
    t = ny_t
    # Delkortens facit svarar aldrig med bokstäver (Kunskapsgymmet blandar alternativen). 3.10 b, 3.12 c och 3.21 c
    # svarade ”A.” eller ”B.”; noder som heter A eller B (”Noden B”) räknas inte som bokstavssvar.
    for d in u["spelDelar"]:
        ratt = [x["txt"] for x in d.get("alternativ") or [] if x["ratt"]]
        m = re.search(r'Svar:</strong> ([A-D])\.</p>', d["s"])
        if len(ratt) == 1 and m and not ratt[0].endswith(" " + m[1]) and ratt[0] != m[1]:
            d["s"] = d["s"].replace(m[0], "Svar:</strong> " + ratt[0].rstrip(".") + ".</p>")
        if isinstance(d.get("rättSvar"), list) and re.search(r'Svar:</strong> [A-D](?:, [A-D])* och [A-D]\.</p>', d["s"]):
            txt = " och ".join("”" + x.rstrip(".") + "”" for x in d["rättSvar"])
            d["s"] = re.sub(r'(Svar:</strong> )[A-D](?:, [A-D])* och [A-D]\.(</p>)',
                            lambda x: x.group(1) + txt + "." + x.group(2), d["s"])
    assert intro in t, id_
    for a in VARIANTER:
        assert a not in t, (id_, a)
    if t != t0 or intro != i0 or s != s0 or f0 != [d["fraga"] for d in u["spelDelar"]] + [d["s"] for d in u["spelDelar"]]:
        logg.append(id_)
    u["t"], u["spelIntro"], u["s"] = t, intro, s


def main():
    skriv = "--skriv" in sys.argv
    src = open(BANK, encoding="utf-8", newline="").read()
    i, j = src.index("["), src.rindex("]") + 1
    bank = json.loads(src[i:j])
    logg = []
    for u in bank:
        if u["id"].startswith("3."):  # id-prefixet är det gamla kapitlet (kap är 2 sedan 2026-12-01)
            bearbeta(u, logg)
    print(len(logg), "uppgifter ändrade")
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    if skriv and ut != src:
        open(BANK, "w", encoding="utf-8", newline="").write(ut)
        print("skrivet")


if __name__ == "__main__":
    main()
