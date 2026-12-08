"""Ledtrådar Ma3c fler_extremvarde (8 december 2026), omgång 27.

3.161 hade en lång mall (”Här är målfunktionen redan given. Derivera den direkt, bestäm de punkter där derivatan är
nollna …”) med ett stavfel, och 3.157 hade en allmän text om hur en optimeringslösning byggs upp. 3.98, 3.129, 3.222
och 3.377 började med ”… är redan given”. Flera ledtrådar hade x, T(t), C(t) och t = 0 som vanlig text (3.98, 3.348,
3.350, 3.378, 3.381, 3.453, 3.1337, 3.1339, 3.1341). Varje kort får en ledtråd för just sin modell.
"""

L = {
    '3.98': r'Lös \(V^{\prime}(x)=0\). Tänk på att \(x\) räknas i tiotal enheter och \(V\) i hundratal kronor.',
    '3.129': r'Var byter \(A^{\prime}(x)\) tecken från positivt till negativt?',
    '3.157': r'Kalla det ena talet \(x\). Då är det andra \(\frac{64}{x}\). Skriv summan som en funktion av \(x\).',
    '3.161': r'Lös \(V^{\prime}(x)=0\). Vad händer med vinsten när \(x\) blir mycket stort?',
    '3.222': r'Multiplicera ut \(V(x)\) innan du deriverar. Bara en lösning till \(V^{\prime}(x)=0\) ligger i intervallet.',
    '3.348': r'Lös \(I^{\prime}(x)=0\). Kom ihåg att \(x\) är antalet höjningar, inte priset.',
    '3.350': r'Lös \(V^{\prime}(x)=0\). Frågan gäller \(x\), inte vinsten.',
    '3.377': r'Bestäm var \(h^{\prime}(x)=0\). Frågan gäller höjden, så sätt in det \(x\)-värdet i \(h(x)\).',
    '3.378': r'Lös \(V^{\prime}(x)=0\) och sätt in \(x\)-värdet i \(V(x)\).',
    '3.381': r'Lös \(h^{\prime}(x)=0\) och beräkna höjden för det \(x\)-värdet.',
    '3.453': r'Derivatan är linjär. Lös \(V^{\prime}(x)=0\) och sätt in \(x\)-värdet i \(V(x)\).',
    '3.1337': r'Sätt derivatan lika med noll och lös ut \(x\).',
    '3.1339': r'Bestäm först när temperaturen slutar stiga. Sätt sedan in den tiden i \(T(t)\).',
    '3.1341': r'Derivatan har två nollställen i intervallet. Jämför \(C(t)\) där och i ändpunkterna \(t=0\) och \(t=7\).',
}
