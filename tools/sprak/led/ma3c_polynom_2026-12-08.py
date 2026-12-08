"""Ledtrådar Ma3c polynom (8 december 2026), omgång 20.

Huvudledtrådarna i 1.1018–1.1023 var nästan ordagrant ”Sätt in 1 i varje term och beräkna potenserna först.” och i
1.1024–1.1029 ordagrant ”Vilka termer ger den högsta exponenten när parenteserna multipliceras?”. Varje kort får en
egen ledtråd. 1.284 hade mallfrasen ”Tänk så här: …” och samma ledtråd i båda delkorten, 1.286 nämnde
funktionsvärden fast uppgiften inte har några, 1.01 hade ”alltså” och 1.531 saknade stycke.
"""

L = {
    '1.01': r'I ett polynom har \(x\) bara exponenterna 0, 1, 2, … Kan \(\frac4x\) och \(\sqrt x\) skrivas så?',
    '1.286': r'Ett polynom har bara exponenterna 0, 1, 2, … på \(x\). Vilken exponent har \(x\) i \(\frac1x\) och i \(x^{1/2}\)?',
    '1.531': r'Vilka potenser av \(x\) finns i polynomet? En term som saknas har koefficienten 0.',
    '1.284': {'': r'Sätt in \(x=-1\) och \(x=2\) i varje term. Sätt parentes runt \(-1\) innan du upphöjer.',
              'a': r'Sätt in \(-1\) med parentes: \((-1)^3=-1\) och \((-1)^2=1\).',
              'b': r'Sätt in 2 i varje term. Vad blir \(2\cdot2^3\)?'},
    '1.1018': r'Börja med \(p(2)\): \(2\cdot2^3=16\). Räkna sedan term för term.',
    '1.1019': r'Med \(x=1\) blir alla potenser 1. Då återstår bara koefficienterna och konstanttermen.',
    '1.1020': r'Vad blir \(3x^4\) när \(x=1\) och när \(x=-1\)? En jämn exponent tar bort minustecknet.',
    '1.1021': r'Sätt in 2 i varje term. Börja med potenserna \(2^4=16\) och \(2^3=8\).',
    '1.1022': r'Sätt parentes kring \(-1\). En udda exponent behåller minustecknet, en jämn tar bort det.',
    '1.1023': r'För \(p(1)\) räcker det att addera koefficienterna och konstanttermen. Sätt parentes kring \(-2\).',
    '1.1024': r'Vilken term i varje parentes har högst exponent? Och vilka termer saknar \(x\)?',
    '1.1025': r'Graden får du av de högsta termerna i parenteserna. Vilka par av termer ger tillsammans \(x^2\)?',
    '1.1026': r'Du behöver inte multiplicera ut allt för a) och b). Titta på de högsta termerna och på konstanttermerna.',
    '1.1027': r'Den andra parentesen har en \(x^3\)-term men ingen \(x^2\)-term. Vilka produkter ger då \(x^2\)?',
    '1.1028': r'Sätt \(x=0\) för att få konstanttermen. Vilka två produkter ger en \(x^2\)-term?',
    '1.1029': r'Båda parenteserna har grad 2. Vilken grad får produkten? Två produkter ger en \(x^2\)-term.',
}
