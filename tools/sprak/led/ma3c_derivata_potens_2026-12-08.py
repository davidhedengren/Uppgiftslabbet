"""Ledtrådar Ma3c derivata_potens (8 december 2026), omgång 28.

28 kort hade någon av tre mallar, ofta med ”Tänk så här:” eller ”Viktigt steg:” först: ”Det centrala steget är
potensregeln. Behandla termerna oberoende av varandra …”, ”Använd potensregeln term för term: exponenten flyttas fram
som faktor …” och ”Varje term deriveras för sig. För en term ax^n blir derivatan …”. 2.82, 2.92, 2.97, 2.102 och 2.740
hade x som vanlig text, och 2.566 var för kort. Varje kort får en ledtråd för just sina termer.
"""

L = {
    '2.14': r'Konstanterna \(-7\) och 3 försvinner när du deriverar. Vad blir derivatan av \(5x\)?',
    '2.18': r'I b) kan du skriva \(\frac{x^4}{2}\) som \(\frac12x^4\). Koefficienten \(\frac12\) följer med.',
    '2.22': r'Skriv \(\sqrt{x}=x^{1/2}\), \(\frac{3}{x}=3x^{-1}\) och \(\frac{5}{x^2}=5x^{-2}\) innan du deriverar.',
    '2.26': r'I c) är exponenterna \(\frac52\) och \(\frac12\). Vilka blir de nya exponenterna när du drar bort 1?',
    '2.62': r'Termen \(-x^3\) har koefficienten \(-1\). Vad blir derivatan av konstanten 3?',
    '2.66': r'Exponenten flyttas ner som faktor, så \(3x^4\) ger \(3\cdot4x^3\). Gör likadant med de andra termerna.',
    '2.70': r'I \(4x^4\) multipliceras exponenten 4 med koefficienten 4. Termen \(-5x\) har derivatan \(-5\).',
    '2.78': r'Derivera term för term. Vad blir derivatan av \(-2x^3\) och av \(2x^2\)?',
    '2.82': r'I b) går det inte att derivera faktorerna var för sig. Multiplicera först in \(x\) i parentesen.',
    '2.92': r'Skriv b) som en summa genom att multiplicera in \(x\). Derivera sedan term för term.',
    '2.97': r'Multiplicera först in \(x\) i a). Derivera sedan varje term för sig.',
    '2.102': r'I a) multiplicerar du först in \(x\) så att funktionen blir en summa av potenser.',
    '2.112': r'I b) skriver du \(\sqrt{x}\) som \(x^{1/2}\). Den nya exponenten blir negativ.',
    '2.117': r'Multiplicera in \(\sqrt{x}=x^{1/2}\) i b) så att du får en summa av potenser.',
    '2.122': r'I b) delar du varje term i täljaren med \(x^3\). Skriv sedan \(\frac{4}{x^3}\) som en potens.',
    '2.127': r'Dela varje term i täljaren med nämnaren. I a) blir det \(5x^{1/2}+x^{-1}\).',
    '2.190': r'Exponenten ska minska med 1 när du deriverar. Vad är \(-3-1\)?',
    '2.207': r'I c) är exponenterna negativa. Exponenten \(-2\) blir \(-3\) när du deriverar.',
    '2.212': r'Skriv \(x\sqrt{x}=x^{3/2}\) och \(\frac{6}{x}=6x^{-1}\). Skriv svaret med rot och bråk till sist.',
    '2.301': r'I c) skriver du \(\frac{2}{x}\) som \(2x^{-1}\) innan du deriverar.',
    '2.302': r'Skriv \(3\sqrt{x}=3x^{1/2}\) och \(\frac{1}{x^2}=x^{-2}\). Derivera sedan med potensregeln.',
    '2.303': r'I a) är \(\frac{x^4}{2}=\frac12x^4\). I b) skriver du \(\frac{5}{x}\) som \(5x^{-1}\).',
    '2.304': r'Skriv \(4\sqrt{x}\) som \(4x^{1/2}\) och \(\frac{3}{x^3}\) som \(3x^{-3}\).',
    '2.390': r'Konstanten 7 försvinner. Vad blir derivatan av \(-5x^2\)?',
    '2.391': r'Derivera varje term för sig. En term \(kx\) har derivatan \(k\).',
    '2.392': r'Exponenten 5 flyttas ner som faktor. Vad blir derivatan av \(4x^2\) och av \(-9\)?',
    '2.393': r'Skriv \(5\sqrt{x}\) som \(5x^{1/2}\). Vad blir \(\frac12-1\)?',
    '2.394': r'Skriv \(\frac{4}{x}\) som \(4x^{-1}\) och derivera med potensregeln.',
    '2.395': r'Skriv \(\frac{3}{x^2}\) som \(3x^{-2}\). Exponenten \(-2\) blir \(-3\).',
    '2.396': r'Termen \(x\) har derivatan 1. Derivera sedan \(2x^6\) och \(-x^3\) med potensregeln.',
    '2.397': r'Tänk på minustecknet framför \(4x^3\). Konstanten \(-2\) försvinner.',
    '2.398': r'Skriv \(\frac{3x^4}{2}\) som \(\frac32x^4\). Koefficienten \(\frac32\) multipliceras med exponenten.',
    '2.566': r'Skriv \(\frac{2}{3x}\) som \(\frac23x^{-1}\) innan du deriverar.',
    '2.740': r'Här är lutningen känd och \(x\) okänt. Lös ekvationen \(f^{\prime}(x)=\frac16\).',
}
