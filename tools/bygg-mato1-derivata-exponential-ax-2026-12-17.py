r"""Ma3c derivata_exponential: åtta kort om a^x på nivå 3–5 (2026-12-17).

Användaren 2026-12-17: derivata_exponential ska handla om a^x, och e flyttas (tools/mato1-exponential-ordning-2026-12-17.py).
Efter flytten hade området 52 kort, varav 8 på nivå 3 och 1 på nivå 4. De nya korten använder bara det som är känt i
området: derivatan av en exponentialfunktion är proportionell mot funktionsvärdet, f'(x) = k·f(x), där k = f'(0)/f(0)
läses av eller ges av en räknare. Ingen e och ingen ln; lg (Ma2) används i ett kort på nivå 5.

Nivå 3 (3), nivå 4 (3), nivå 5 (2). Inga svar upprepar ett annat kort i området (kontrolleras av Omgang.main).

  python -X utf8 tools/bygg-mato1-derivata-exponential-ax-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang  # noqa: E402
from a_uppgifter_hjalp import mt, p, li  # noqa: E402

G = Omgang('derivata_exponential', 2, ['1b', '1c'], 'ma3 derivata_exponential ax 2026-12-17', fil='uppgiftermato1.js')
K = G.K
FP, FG = 'Derivatan är proportionell mot funktionsvärdet', 'Proportionalitet i grafer och tabeller'
KAX = r'Bestäm \(k\) i \(f^{\prime}(x)=k\cdot f(x)\): \(k=\dfrac{f^{\prime}(0)}{f(0)}\)'


def nara(a, b, e=1e-6):
    assert abs(a - b) < e, (a, b)


def bygg():
    # ================================================================== nivå 3
    nara(9 * math.log(3), 9.9, 0.02)
    K(FP, 3, p(r'För funktionen \(f(x)=3^x\) ger en räknare att \(f^{\prime}(0)\approx1{,}10\). Bestäm \(f^{\prime}(2)\).'),
      [li(r'För \(a^x\) gäller \(f^{\prime}(x)=f^{\prime}(0)\cdot a^x\)', p(r'Derivatan är proportionell mot funktionsvärdet. Eftersom \(f(0)=3^0=1\) är proportionalitetskonstanten lutningen i \(x=0\).')),
       li(r'Sätt in \(x=2\)', mt(r'f^{\prime}(2)\approx1{,}10\cdot3^2=1{,}10\cdot9=9{,}9'))],
      r'\(f^{\prime}(2)\approx9{,}9\)', 'Derivatan av 3^x är f′(0) gånger funktionsvärdet. Vad är f(2)?', 9.9, tol=0.05, mr=True)

    K(FG, 3, p(r'För en exponentialfunktion \(f\) gäller att \(f(0)=40\) och \(f^{\prime}(0)=-6\). Bestäm \(f^{\prime}(x)\) i den punkt där \(f(x)=10\).'),
      [li(KAX, mt(r'k=\frac{-6}{40}=-0{,}15')),
       li(r'Där \(f(x)=10\)', mt(r'f^{\prime}(x)=-0{,}15\cdot10=-1{,}5'))],
      r'\(f^{\prime}(x)=-1{,}5\)', 'Bestäm först talet k ur värdena i x = 0. Använd sedan f′(x) = k · f(x).', -1.5)

    k = 784 / 20000
    nara(k * 30000, 1176)
    K(FP, 3, p(r'Ett sparkonto innehåller \(K(t)=20\,000\cdot1{,}04^t\) kronor efter \(t\) år. En räknare ger \(K^{\prime}(0)\approx784\).') +
      p('Hur snabbt växer kapitalet när det är 30 000 kr?'),
      [li(r'Bestäm \(k\) i \(K^{\prime}(t)=k\cdot K(t)\)', mt(r'k=\frac{K^{\prime}(0)}{K(0)}\approx\frac{784}{20\,000}=0{,}0392')),
       li(r'När \(K(t)=30\,000\)', mt(r'K^{\prime}(t)\approx0{,}0392\cdot30\,000\approx1\,176')),
       li('Tolkning', p('När kapitalet är 30 000 kr växer det med cirka 1 180 kr per år.'))],
      'Cirka 1 180 kr per år', 'Tillväxthastigheten är proportionell mot kapitalet. Bestäm talet k ur värdena när t = 0.',
      1176, enhet='kr/år', tol=6, mr=True)

    # ================================================================== nivå 4
    k = 3.47 / 5
    nara(k * 20, 13.88)
    K(FG, 4, p(r'Grafen till exponentialfunktionen \(f\) går genom punkterna \((0,\,5)\) och \((2,\,20)\). I punkten \((0,\,5)\) har tangenten lutningen \(3{,}47\).') +
      p(r'Bestäm tangentens lutning i punkten \((2,\,20)\).'),
      [li(KAX, mt(r'k=\frac{3{,}47}{5}\approx0{,}694')),
       li(r'I punkten \((2,\,20)\)', mt(r'f^{\prime}(2)\approx0{,}694\cdot20\approx13{,}9')),
       li('Lutningen växer lika mycket som funktionsvärdet', p('Funktionsvärdet blir fyra gånger så stort, och då blir också lutningen fyra gånger så stor: 4 · 3,47 ≈ 13,9.'))],
      r'\(f^{\prime}(2)\approx13{,}9\)', 'Lutningen är ett tal gånger funktionsvärdet. Hur många gånger större är f(2) än f(0)?',
      13.88, tol=0.1, mr=True)

    nara(math.sqrt(2) ** 2, 2)
    K(FP, 4, p(r'För funktionen \(f(x)=a^x\), där \(a\gt1\), är tangentens lutning i \(x=2\) dubbelt så stor som i \(x=0\). Bestäm \(a\).'),
      [li(r'Derivatan är proportionell mot funktionsvärdet: \(f^{\prime}(x)=k\cdot a^x\)', mt(r'\begin{aligned}f^{\prime}(0)&=k\cdot a^0=k\\f^{\prime}(2)&=k\cdot a^2\end{aligned}')),
       li(r'Lutningen i \(x=2\) är dubbelt så stor: \(k\cdot a^2=2k\)', mt(r'a^2=2\quad\Rightarrow\quad a=\sqrt2\approx1{,}41')),
       li(r'Bara den positiva roten fungerar', p(r'Basen i en exponentialfunktion är positiv, och här är \(a\gt1\).'))],
      r'\(a=\sqrt2\approx1{,}41\)', 'Skriv lutningarna som k · f(0) och k · f(2). Vad måste då gälla för f(2)?',
      math.sqrt(2), tol=0.01)

    n = 50 / (29.1 / 500)
    K(FP, 4, p(r'Antalet djur i en population är \(N(t)=500\cdot1{,}06^t\), där \(t\) är tiden i år. En räknare ger \(N^{\prime}(0)\approx29{,}1\).') +
      p('Hur många djur finns det när populationen växer med 50 djur per år?'),
      [li(r'Bestäm \(k\) i \(N^{\prime}(t)=k\cdot N(t)\)', mt(r'k=\frac{29{,}1}{500}=0{,}0582')),
       li(r'Lös \(k\cdot N=50\)', mt(r'N=\frac{50}{0{,}0582}\approx859'))],
      'Cirka 859 djur', 'Tillväxthastigheten är k gånger antalet djur. Bestäm k och lös sedan k · N = 50.',
      n, tol=2, mr=True)

    # ================================================================== nivå 5
    k = -23.0 / 80
    m = 5 / -k
    t = math.log10(m / 80) / math.log10(0.75)
    nara(round(t, 1), 5.3)
    K(FP, 5, p(r'Mängden av ett läkemedel i blodet är \(M(t)=80\cdot0{,}75^t\) mg, där \(t\) är tiden i timmar. En räknare ger \(M^{\prime}(0)\approx-23{,}0\).') +
      p('Efter hur lång tid minskar mängden med 5 mg per timme?'),
      [li(r'Bestäm \(k\) i \(M^{\prime}(t)=k\cdot M(t)\)', mt(r'k=\frac{-23{,}0}{80}=-0{,}2875')),
       li(r'Mängden när \(M^{\prime}(t)=-5\)', mt(r'-0{,}2875\cdot M=-5\quad\Rightarrow\quad M=\frac{5}{0{,}2875}\approx17{,}39')),
       li(r'Lös \(80\cdot0{,}75^t=17{,}39\) med lg', mt(r'\begin{aligned}0{,}75^t&\approx\frac{17{,}39}{80}\approx0{,}2174\\t&=\frac{\lg0{,}2174}{\lg0{,}75}\approx5{,}3\end{aligned}'))],
      'Efter cirka 5,3 timmar', 'Bestäm först hur mycket läkemedel som finns kvar när det minskar med 5 mg per timme. När finns den mängden kvar?',
      t, enhet='h', tol=0.05, mr=True)

    nara(2 ** 1.5, 8 * 0.5 ** 1.5)
    K(FG, 5, p(r'För funktionerna \(f(x)=2^x\) och \(g(x)=8\cdot0{,}5^x\) gäller att \(f^{\prime}(x)=k\cdot f(x)\) och \(g^{\prime}(x)=-k\cdot g(x)\), med samma tal \(k\gt0\).') +
      p(r'För vilket \(x\) har tangenterna till graferna motsatta lutningar?'),
      [li(r'Motsatta lutningar: \(f^{\prime}(x)=-g^{\prime}(x)\)', mt(r'k\cdot2^x=k\cdot8\cdot0{,}5^x\quad\Rightarrow\quad2^x=8\cdot2^{-x}')),
       li(r'Multiplicera med \(2^x\)', mt(r'\begin{aligned}2^{2x}&=8=2^3\\2x&=3\\x&=1{,}5\end{aligned}')),
       li('Det är där graferna skär varandra', p(r'Lutningarna är lika stora men har olika tecken just där \(f(x)=g(x)\).'))],
      r'\(x=1{,}5\)', 'Skriv båda lutningarna med k. Talet k försvinner när du sätter dem lika med varandra.', 1.5)


bygg()
G.main({3: 3, 4: 3, 5: 2})
