# Ma3c talet_e: facit enligt FACITMALL för fyra äldre kort med tunna facit, ”alltså” och ”initialt” (2026-12-08, omgång 17).
DAX = r"Derivatan av en exponentialfunktion: \(D(a^x)=a^x\ln a\)"

F = {
    '2.159': ([
        (DAX, r"D(a^x)=a^x\ln a"),
        (r"Derivatan är lika med \(a^x\) bara om faktorn \(\ln a\) är 1", r"a^x\ln a=a^x\quad\Leftrightarrow\quad\ln a=1",
         r"Vi får dividera med \(a^x\), eftersom \(a^x\gt0\) för alla \(x\)."),
        (r"Definitionen av \(\ln\): \(\ln a=1\) betyder \(a=e^1\)", r"a=e",
         r"Ekvationen \(\ln a=1\) har bara en lösning. Därför är \(e\) den enda basen där \(a^x\) är sin egen derivata."),
    ], r"Derivatan av \(a^x\) är \(a^x\ln a\), och den är lika med \(a^x\) bara när \(\ln a=1\), det vill säga när \(a=e\)."),
    '2.169': ([
        (DAX, r"f^{\prime}(x)=2^x\ln2,\qquad g^{\prime}(x)=e^x"),
        (r"Lutningarna där \(x=0\) (\(a^0=1\))", r"f^{\prime}(0)=\ln2\approx0{,}69,\qquad g^{\prime}(0)=e^0=1"),
        (r"Störst lutning betyder snabbast ökning", None,
         r"Grafen till \(g(x)=e^x\) är brantare i \(x=0\), så den växer snabbast där."),
    ], r"\(g(x)=e^x\) växer snabbast där \(x=0\), eftersom \(g^{\prime}(0)=1\) är större än \(f^{\prime}(0)=\ln2\approx0{,}69\)."),
    '2.174': ([
        (r"Tangentens lutning är koefficienten framför \(x\) i \(y=1+2x\)", r"k=2"),
        (DAX + r" med \(x=0\)", r"y^{\prime}(0)=a^0\ln a=\ln a"),
        (r"Sätt \(\ln a=2\) och använd definitionen av \(\ln\)", r"a=e^2\approx7{,}39"),
        (r"Tangeringspunkten stämmer: \(a^0=1\)", None, r"Linjen \(y=1+2x\) går genom \((0,\,1)\), precis som kurvan."),
    ], r"\(a=e^2\approx7{,}39\)"),
    '2.179': ([
        (r"Sätt in \(x=0\) i \(f(x)=C\cdot a^x\) (\(a^0=1\))", r"f(0)=C=6"),
        (r"Derivatan av \(C\cdot a^x\): \(f^{\prime}(x)=C\cdot a^x\ln a\)", r"f^{\prime}(0)=6\ln a=3"),
        (r"Lös ut \(\ln a\) och använd definitionen av \(\ln\)", r"\ln a=\frac12\quad\Rightarrow\quad a=e^{1/2}=\sqrt e\approx1{,}65"),
    ], r"\(C=6\) och \(a=\sqrt e\approx1{,}65\)"),
}
