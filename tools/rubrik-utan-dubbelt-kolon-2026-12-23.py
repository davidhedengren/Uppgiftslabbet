# Omgång 74: rubriker i facit av formen "sak: annan sak: formel" får bara ett kolon.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

RUB = re.compile(r'<p class="facit-rubrik">((?:(?!</p>)[\s\S])*)</p>')
F = r'(\\\((?:(?!\\\))[\s\S])*\\\))'   # en formel
FRI = 'Frilägg kroppen: rita bara krafter som verkar på den: '


def helt(gammal, ny, text=''):
    return re.compile(re.escape(gammal)), lambda m: (ny, text)


NY = {
    'fy1': [
        helt(r'Samma målgång betyder samma tid: Tid med konstant fart: \(t=\dfrac{s}{v}\)', r'Tid med konstant fart: \(t=\dfrac{s}{v}\)', 'Samma målgång betyder samma tid för båda.'),
        (re.compile(r'(Accelerationsfasen|Fartökningen) \([Hh]astighetsformeln: ' + F + ' och tidlösa formeln: ' + F + r'\)'),
         lambda m: ('Hastighetsformeln: ' + m[2] + ' och tidlösa formeln: ' + m[3], 'Börja med ' + {'A': 'accelerationsfasen', 'F': 'fartökningen'}[m[1][0]] + '.')),
        helt(r'Vändning där grafen skär \(t\)-axeln: \(v=0\), hastighetsformeln: \(v=v_0+at\)', r'Hastighetsformeln: \(v=v_0+at\) med \(v=0\)', r'Bilen vänder där grafen skär \(t\)-axeln.'),
        (re.compile(r'Vila längs (planet|backen|rampen): friktionen tar ut \\\(mg\\sin\\alpha\\\): \\\(f=(mg\\sin\\alpha|F_x)\\\)( uppför)?'),
         lambda m: ('Vila längs ' + m[1] + r': \(f=' + m[2] + r'\)' + (', riktad uppför' if m[3] else ''), 'Friktionen är lika stor som tyngdkraftens komposant längs ' + m[1] + '.')),
        helt(r'Newtons första lag: svävning ger \(F_{\text{res}}=0\): \(4F=mg\)', r'Newtons första lag: svävning ger \(F_{\text{res}}=0\)', r'Kraften från de fyra rotorerna bär upp tyngden: \(4F=mg\).'),
        helt(FRI + 'understa boken', 'Frilägg den understa boken: rita bara krafter som verkar på den'),
        helt(FRI + 'klossen', 'Frilägg klossen: rita bara krafter som verkar på den'),
        helt(FRI + 'vikten', 'Frilägg vikten: rita bara krafter som verkar på den'),
        helt(FRI + 'bara den övre boken', 'Frilägg den övre boken: rita bara krafter som verkar på den'),
        helt(FRI + 'bara personen', 'Frilägg personen: rita bara krafter som verkar på personen'),
        (re.compile(r'(Hookes lag: ' + F + ') och newtons andra lag: ([\\s\\S]*)'), lambda m: (m[1] + ' och Newtons andra lag: ' + m[3], '')),
        helt(r'Olika friktionstal: Hela systemet: \(F_{\text{res}}=m_{\text{tot}}a\)', r'Hela systemet med olika friktionstal: \(F_{\text{res}}=m_{\text{tot}}a\)'),
        helt(r'Hela fjädern är två halvor i serie: Seriekoppling: \(\dfrac{1}{k_s}=\dfrac{1}{k_1}+\dfrac{1}{k_2}\)', r'Seriekoppling: \(\dfrac{1}{k_s}=\dfrac{1}{k_1}+\dfrac{1}{k_2}\)', 'Hela fjädern är två halvor i serie.'),
        helt(r'Efter 2,00 s: Hastighetsformeln: \(v=v_0+at\) och sträckformeln från vila: \(s=\dfrac{at^2}{2}\)', r'Hastighetsformeln: \(v=v_0+at\) och sträckformeln från vila: \(s=\dfrac{at^2}{2}\)', 'Räkna ut fart och sträcka efter 2,00 s.'),
        (re.compile(r'Tippgräns: tyngdpunkten rakt över kanten: ' + F), lambda m: ('Tippgräns: ' + m[1], 'I gränsläget ligger tyngdpunkten rakt över kanten.')),
        helt(r'Ideal trissa: samma spännkraft \(F_s\) i hela snöret: \(F_s\) är viktens tyngd', r'Ideal trissa: samma spännkraft \(F_s\) i hela snöret', 'Spännkraften är lika stor som viktens tyngd.'),
        helt(r'Energiprincipen: tillfört arbete \(=\) ökad energi \(+\) förluster: \(W=\Delta E_p+|W_f|\)', r'Energiprincipen: \(W=\Delta E_p+|W_f|\)', 'Det tillförda arbetet är den ökade energin plus förlusterna.'),
        (re.compile(r'Newtons andra lag: \\\(F_{\\text{res}}=ma\\\) för B och C( nedåt)?: (\\\(m_{BC}g-F_s=m_{BC}a\\\))'),
         lambda m: ('Newtons andra lag för B och C: ' + m[2], '')),
    ],
    'ma1': [
        (re.compile(r'Vänster led: samla (\\\([a-z]\\\))-termerna: ' + F + r' · Höger led: samla \1-termerna: ' + F), lambda m: ('Samla ' + m[1] + '-termerna i båda leden: ' + m[2] + ' och ' + m[3], '')),
        (re.compile(r'Vänster led: samla \\\([a-z]\\\)-termerna: ' + F + ' och talen: ' + F), lambda m: ('Samla termerna i vänster led: ' + m[1] + ' och ' + m[2], '')),
        (re.compile(r'Vänster led: samla (\\\([a-z]\\\)-termerna|talen): ' + F), lambda m: ('Samla ' + m[1] + ' i vänster led: ' + m[2], '')),
        helt(r'Plustecken framför parentesen: parentesen kan tas bort utan att tecknen ändras: \((2x-3)=2x-3\)', r'Plustecken framför \((2x-3)\): tecknen ändras inte'),
        helt('Plustecken framför parentesen: tecknen ändras inte', r'Plustecken framför \((2x-3)\): tecknen ändras inte'),
    ],
    'mato1': [
        # Varje kort i fler_extremvarde ska ha minst en rubrik med formel.
        helt('Avståndsformeln i kvadrat', r'Avståndsformeln i kvadrat: \(d^2=(x_2-x_1)^2+(y_2-y_1)^2\)'),
        helt(r'Sinus = y-koordinaten: positiv i kvadrant 1 och 2: spegla i \(y\)-axeln', r'Spegla i \(y\)-axeln: samma \(y\)-koordinat ger samma sinus', 'Sinus är positiv i första och andra kvadranten.'),
        (re.compile(r'Konstant integrand: rektangel med höjd · bredd: \\\((\d)\\cdot ([ab])\\\)'),
         lambda m: ('Konstant integrand ger en rektangel: höjd · bredd', '')),
        helt(r'Roten som potens: \(\sqrt x=x^{1/2}\) och Negativ exponent: \(\dfrac{1}{x^n}=x^{-n}\)', r'Roten som potens: \(\sqrt x=x^{1/2}\) och negativ exponent: \(\dfrac{1}{x^n}=x^{-n}\)'),
    ],
}


def main(skriv, ex):
    for kurs, regler in NY.items():
        k = Kortbyte(kurs)
        traff = [0] * len(regler)

        def byt(m, uid, top):
            r = m.group(1)
            for i, (mon, f) in enumerate(regler):
                t = mon.fullmatch(r)
                if t:
                    rub, text = f(t)
                    # Texten läggs bara till om steget inte redan börjar med den.
                    traff[i] += 1
                    ut = '<p class="facit-rubrik">' + rub + '</p>' + ('<p>' + text + '</p>' if text else '')
                    if ex and top:
                        print(kurs, uid, '|', re.sub(r'<[^>]+>', '/', ut), '->', re.sub(r'<[^>]+>', '/', m.string[m.end():m.end() + 110]))
                    return ut
            return m.group(0)

        for uid in list(k.Q):
            q = k.kopia(uid)
            for o in [q] + [d for d in q.get('spelDelar') or [] if isinstance(d, dict)]:
                if isinstance(o.get('s'), str):
                    o['s'] = RUB.sub(lambda m: byt(m, uid, o is q), o['s'])
            if q != k.Q[uid]:
                k.byt(q)
        if ex:
            print('utan träff:', [i for i, n in enumerate(traff) if not n])
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--ex' in sys.argv)
