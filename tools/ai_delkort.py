"""Kunskapsgymmets elevkort när tidigare delar är dolda. Se AI_DELKORT_GRANSKNING_2026-12-17.md."""

# Arbetsbladets tomma kolumner är stöd medan elevens svar har färre fält.
TABELL = {
    "1.04a": "I vilken ordning tar BFS ut noderna ur kön, från S till och med målet?",
    "1.05a": "I vilken ordning tar DFS ut noderna ur stacken, från S till och med målet?",
    "1.13a": "I vilken ordning tar BFS ut rutorna ur kön, från A1 till och med målet?",
    "1.21a": "Vilka noder finns kvar i FIFO-kön respektive stacken efter att T har lagts in?",
    "1.23a": "I vilken ordning tar BFS ut noderna ur kön, från S till och med målet?",
    "1.29a": "I vilken ordning tar DFS ut noderna ur stacken, från S till och med målet?",
    "2.21a": "I vilken ordning tar A* ut noderna från S till och med M? Ange också f(n) för varje nod när den tas ut.",
    "2.30b": "I vilken ordning tar A* ut noderna från S till och med M?",
    "2.32a": "Bestäm g(n), h(n) och f(n) för var och en av rutorna P, Q och R.",
    "2.33a": "I vilken ordning tar A* ut rutorna ur öppna listan, från A2 till och med målet?",
}

FRAGA = {
    "1.22b": "Efter att S har tagits ut står A först i kön. I vilken ordning tar BFS ut noderna från och med A tills målet tas ut?",
    "1.28a": "Vilka noder ligger kvar i stacken efter det sista steget?",
    "2.32b": "Vilken av rutorna P, Q och R har högst f(n)?",
    "3.52c": "Lövet L1 ändras från 3 till 8. Övriga löv är som i bilden. Vilket värde får roten nu?",
    "3.60c": "Vad händer med antalet undersökta löv och rotens värde när B:s två löv byter plats?",
    "3.78b": "A har värdet 5. B:s löv undersöks i ordningen 4, 9, 7, 8. Hur många av dem behöver undersökas?",
    "3.80c": "Datorn har redan hittat ett drag som ger 3 poäng. Hur många av C:s tre svar behöver den bedöma?",
    "4.10c": "En modell känner igen trafikskyltar på träningsbilderna men fungerar sämre på nya bilder. Hur kan man minska överanpassningen?",
    "4.31c": "Modellen har 98 % träffsäkerhet men missar alla bedrägerier. Vad visar det?",
    "4.45b": "Bestäm medelkvadratfelet för linje B, alltså medelvärdet av felen i kvadrat.",
    "4.45c": "Linje A har medelkvadratfelet 0,5 och linje B har medelkvadratfelet 2,5. Vilken linje passar bäst till mätningarna?",
    "4.46c": "En modell har felen 0, 2 och −3. Varför kvadrerar man felen innan man lägger ihop dem?",
    "4.49b": "Efter första steget är w = 2,5. Vilket värde har w efter andra steget?",
    "4.50b": "I startpunkten w = 1 är lutningen −6. Vilket värde får w efter ett steg?",
    "4.50c": "Efter första steget är w = 4. Vad händer med w i nästa steg?",
    "4.51b": "Det första steget går från w = 4 till w = −2. Har w kommit närmare minimum eller längre ifrån?",
    "4.54c": "Efter första steget är w = 8. Hur stort är felet E(w) då?",
    "4.54d": "Efter första steget är w = 8. Vilket värde har w efter andra steget?",
    "4.69b": "Kunderna som stannade 10, 11 och 15 minuter hamnar i klustret med startcentrum 12. Vilket blir det nya centrumet?",
    "4.70c": "Eleverna P4, P5 och P6 tillhör C2. Vilka koordinater får C2 när det flyttas till medelvärdet av deras punkter?",
    "4.71b": "Husen vid kilometer 8 och 9 tillhör klustret med startcentrum vid kilometer 9. Vid vilken kilometer hamnar det nya centrumet?",
    "4.72b": "Efter första tilldelningen hör mätningarna 2, 6, 7, 8 och 12 till C2. Vilket värde får C2 när det flyttas?",
    "4.72d": "Efter andra tilldelningen hör mätningarna 1 och 2 till C1. Vilket värde får C1 efter den andra flytten?",
    "4.75c": "Summan av de kvadrerade avstånden är 4 för gruppering A och 14 för gruppering B. Vilken gruppering är bäst enligt k-means?",
    "4.80b": "Den viktade summan utan bias är 2. Vad blir z när du lägger till bias?",
    "4.80c": "Vad är bias i en neuron?",
    "4.85b": "Den övre figuren visar startvärdet b = −6. Beräkna z med det nya värdet b = −4 i figuren nedan.",
    "4.86b": "Den viktade summan utan bias är 10 och z = 7. Vilket värde har bias b?",
    "4.90b": "När x₁ = 1 och x₂ = 0 blir z = 1. Vad skickar neuronen ut?",
    "4.92b": "När x₁ = 3 och x₂ = 2 blir z = 5. Vad skickar neuronen ut?",
    "4.95b": "Den första neuronen skickar ut h = 3. Vad skickar den andra neuronen ut?",
}

LEDTRAD = {
    "1.18c": "Jämför antalet steg när DFS prövar uppåt först med antalet steg när DFS prövar nedåt först.",
    "1.76c": "Följ DFS från roten. I vilken gren ligger målet, och vilken gren undersöks först?",
    "1.105c": "Prova ett öppet rutnät med två rader och tre kolumner. Vilken ruta ligger längst från start?",
    "1.106c": "Pröva k = 2. Du kan gå två steg åt höger, två nedåt eller ett åt varje håll.",
    "2.16c": "Vilka hinder tar du hänsyn till när du går, men inte när du räknar h(n)?",
    "2.32b": "Lägg ihop g(n) och h(n) för varje markerad ruta och jämför summorna.",
    "2.52c": "Pröva även vägar med tre kanter från S till M. Lägg ihop kostnaderna längs varje väg.",
    "3.52c": "Räkna om A med löven 8 och 6. Jämför sedan A med B enligt regeln för roten.",
    "3.60c": "Pröva att läsa 3 först och sedan att läsa 9 först. När kan du sluta undersöka B?",
    "3.78c": "En MIN-nod kan bara behålla eller sänka sitt bästa värde när fler löv undersöks. När når den gränsen för beskärning?",
    "4.45b": "Jämför varje mätvärde med värdet på linje B, kvadrera felen och ta medelvärdet.",
    "4.54d": "Beräkna lutningen vid w = 8 och använd uppdateringsregeln en gång.",
    "4.71b": "Ta medelvärdet av de två husens kilometertal.",
    "4.72d": "Ta medelvärdet av mätningarna som hör till C1.",
    "4.80b": "Lägg till bias med det tecken som står i figuren.",
    "4.80c": "Vilken term i z = w₁x₁ + w₂x₂ + b finns kvar när båda indata är noll?",
    "4.81c": "Sätt in x₁ = 1 och x₂ = 1 i formeln och ta med bias.",
    "4.85c": "Vikterna och indata är oförändrade. Vilken term i uttrycket för z ändras?",
    "4.90b": "Jämför z med stegfunktionens tröskel.",
    "4.92b": "Vad gör ReLU med ett positivt tal?",
    "4.95b": "Sätt in 3 i stället för h i den andra neuronens uttryck. Använd sedan ReLU.",
    "4.95c": "Tänk på vilka tal som justeras när nätverket jämför sin förutsägelse med rätt svar.",
}

# Begreppsfrågor som inte behöver tidigare delars figur eller mätvärden.
FRIA = {"3.70c", "4.10c", "4.46c", "4.68c", "4.80c", "4.88d", "4.95c"}


def granska(u):
    for d in u["spelDelar"]:
        k = u["id"] + d["etikett"]
        if k in TABELL or k in FRAGA:
            # Behåll kompletterande figurer, arbetstabeller och den gemensamma h-regeln.
            _, slut, rest = d["fraga"].partition("</p>")
            assert slut, k
            text = TABELL.get(k) or FRAGA[k]
            if k in TABELL:
                assert "<table" in rest, k
                text += " Använd tabellen som stöd."
            if k in {"2.32a", "2.32b", "2.33a"}:
                text += " (h(n) är Manhattanavståndet till målet)"
            d["fraga"] = "<p>" + text + slut + rest
        if k in LEDTRAD:
            d["ledtrad"] = "<p>" + LEDTRAD[k] + "</p>"
        if k in {"2.113c", "2.114c", "2.115c", "2.116c"}:
            given, billigast, _ = u["rättSvar"]
            d["ledtrad"] = (f"<p>Den angivna vägen kostar {given} och den billigaste kostar {billigast}. "
                            "Hur mycket sparar du om du väljer den billigaste?</p>")
        if k in FRIA:
            d["kgFristaende"] = True
            d["t"] = d["fraga"]
