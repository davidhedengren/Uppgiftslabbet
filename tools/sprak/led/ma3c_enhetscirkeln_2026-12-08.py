"""Ledtrådar Ma3c enhetscirkeln (8 december 2026), omgång 29.

Fyra mallar gick igen i 18 kort: ”Placera vinkeln i rätt kvadrant. På enhetscirkeln är cos v x-koordinaten …” (4.66,
4.141–4.150), ”På enhetscirkeln är cosinus x-koordinaten och sinus y-koordinaten. Använd referensvinkeln …”
(4.276–4.279), ”Bestäm referensvinkeln och använd kvadranten för att avgöra tecknet.” (4.280–4.283) och ”Använd
punktens x-koordinat för cosinus och y-koordinat för sinus.” (4.429, 4.445, 4.465, 4.472). 4.240 skrev punkten med
semikolon. Varje kort får en ledtråd för just sin vinkel.
"""

L = {
    '4.66': r'Punkten ligger i andra kvadranten. Vilken vinkel i första kvadranten har \(\cos v=\frac12\)?',
    '4.141': r'\(150^\circ=180^\circ-30^\circ\). Punkten ligger i andra kvadranten, där \(x\lt0\) och \(y\gt0\).',
    '4.144': r'\(225^\circ=180^\circ+45^\circ\). I tredje kvadranten är båda koordinaterna negativa.',
    '4.147': r'\(315^\circ=360^\circ-45^\circ\). I fjärde kvadranten är \(x\gt0\) och \(y\lt0\).',
    '4.150': r'\(330^\circ=360^\circ-30^\circ\). Vilket tecken har \(y\)-koordinaten i fjärde kvadranten?',
    '4.276': r'Punkten för \(30^\circ\) ligger i första kvadranten. Tänk på triangeln med vinklarna \(30^\circ\), \(60^\circ\) och \(90^\circ\).',
    '4.277': r'\(120^\circ=180^\circ-60^\circ\). I andra kvadranten är \(x\)-koordinaten negativ.',
    '4.278': r'Referensvinkeln är \(45^\circ\). Punkten ligger snett nedanför och till vänster om origo.',
    '4.279': r'Referensvinkeln är \(30^\circ\), och punkten ligger strax under positiva \(x\)-axeln.',
    '4.280': r'\(150^\circ=180^\circ-30^\circ\). Punkten ligger på samma höjd som punkten för \(30^\circ\).',
    '4.281': r'\(135^\circ=180^\circ-45^\circ\). Vilket tecken har \(x\)-koordinaten i andra kvadranten?',
    '4.282': r'\(210^\circ=180^\circ+30^\circ\). Punkten ligger mittemot punkten för \(30^\circ\).',
    '4.283': r'\(315^\circ=360^\circ-45^\circ\). Punkten är spegelbilden av punkten för \(45^\circ\) i \(x\)-axeln.',
    '4.429': r'\(120^\circ=180^\circ-60^\circ\). Cosinus är \(x\)-koordinaten. Vilket tecken har den i andra kvadranten?',
    '4.445': r'Ett halvt varv från \((1,\,0)\) hamnar punkten i \((-1,\,0)\). Sinus är \(y\)-koordinaten.',
    '4.465': r'Vilken vinkel i första kvadranten ger en punkt på samma höjd som \(150^\circ\)?',
    '4.472': r'Vinkeln \(180^\circ\) ger punkten \((-1,\,0)\). Cosinus är \(x\)-koordinaten.',
    '4.240': r'Punktens koordinater är \((\cos37^\circ,\,\sin37^\circ)\). Räkna med räknaren i gradläge.',
}
