# Omgång 55: rubriker som bara säger "Sätt in", "Räkna" eller "Lös ekvationen" säger nu vad som räknas ut,
# och två steg i rad med samma rubrik ("Ohms lag") får varsin.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

SI, RU, RA, BE, LO, FO, DE, SV = 'Sätt in', 'Räkna ut', 'Räkna', 'Beräkna', 'Lös ekvationen', 'Förenkla', 'Derivera', 'Svar'
OHM = r'Ohms lag: \(U=RI\)'
PUI = r'Elektrisk effekt: \(P=UI\)'
FORK = r'Derivatan av \(f\) med potensregeln'

# (kurs, id, gammal rubrik, text i steget, ny rubrik)
BYTEN = [
    ('fy1', '3.169', SI, r'\frac{48-0}{12-0}', r'Farten ökar med 48 m/s på 12 s'),
    ('fy1', '4.752', SI, 'h_M=2{,}34', r'Hoppets höjd på Mars: \(h_M=h_J\cdot\dfrac{g_J}{g_M}\)'),
    ('fy1', '5.64', SI, '53', r'Hissen sjunker totalt \(3{,}0+1{,}5\) m'),
    ('fy1', '5.68', SI, '1133', 'Dragkraftens arbete'),
    ('fy1', '9.57', BE, r'2{,}12', 'Aktiviteten efter 20 dygn'),
    ('fy1', '5.211', SI, r'60{,}5', 'Dragkraftens storlek'),
    ('fy1', '5.218', SI, r'\Delta E_k', 'Räkna ut termerna var för sig'),
    ('fy1', '2.301', LO, '72', r'Lös ut farten \(v\)'),
    ('fy1', '3.395', RU, r'\sqrt2', 'Farten från dubbla höjden'),
    ('fy1', '5.238', SI, 'E_{k,B}', 'Rörelseenergin i B'),
    ('fy1', '5.508', SI, 'v_B', r'Bil B har dubbelt så stor fart som bil A'),
    ('fy1', '5.514', SI, r'78', 'Farten när inbromsningen börjar'),
    ('fy1', '5.544', SI, '7566', 'Rörelseenergin efter backen'),
    ('fy1', '5.545', SI, 'Fs=45', 'Räkna ut termerna var för sig'),
    ('fy1', '4.1170', SI, 'k=', 'Kraften 4,0 N ger förlängningen 0,16 m'),
    ('fy1', '4.888', SI, '9{,}82', r'Jämför \(g\) på jorden och på månen'),
    ('fy1', '4.1386', SI, '6{,}67', 'Avståndet till jordens mitt'),
    ('fy1', '8.901', RA, 'mN', 'En niondel av kraften'),
    ('fy1', '8.903', RA, 'mN', 'Den resulterande kraften'),
    ('fy1', '5.838', RA, 'lastbil', 'Fordonens rörelsemängder'),
    ('fy1', '3.902', RA, 'a=', 'Farten ökar med 6 m/s på 3 s'),
    ('fy1', '5.854', SI, 'v=', 'Farten efter fallhöjden 10 m'),
    ('fy1', '5.856', SI, 'h=', r'Höjden när farten är 4,0 m/s längst ned'),
    ('fy2', '2.409', SI, r'\sqrt2', 'Våghastigheten i den lättare strängen'),
    ('fy2', '4.429', SI, r'\alpha_3', 'Vinkeln till tredje ordningens maximum'),
    ('fy2', '4.375', SI, '592', 'Våglängden i vatten'),
    ('fy2', '6.354', SI, 'L_0', 'Paketets egenlängd'),
    ('ma1', '1.20', LO, '3a=18', r'Samla \(a\) i vänsterledet'),
    ('ma1', '1.105', LO, r'\frac{12}{v}', r'Förenkla vänsterledet och lös ut \(v\)'),
    ('ma1', '3.206', LO, 't^2=16', r'Dra roten ur \(t^2=16\)'),
    ('ma1', '4.129', RU, r'20{,}6', 'Rötternas värden'),
    ('ma1', '5.575', LO, '0{,}36', r'Multiplicera med \(r+15\) och lös ut \(r\)'),
    ('ma1', '6.419', LO, '500', 'Dividera uttaget med 0,05'),
    ('ma1', '7.155', LO, '75', 'Glykolen efter bytet ska vara 120 liter'),
    ('ma1', '0.1063', RA, '48', 'Dela 48 med 4 först'),
    ('matf1', '1.167', LO, 'x', r'Lös ut \(x\)'),
    ('matf1', '1.339', LO, 'x', 'Antalet i alla tre mängderna'),
    ('matf1', '1.348', LO, 'x', 'Antalet röda elbilar'),
    ('matf1', '1.351', LO, 'x', 'Antalet i alla tre mängderna'),
    ('matf1', '1.360', LO, 'x', 'Antalet som dricker både kaffe och te'),
    ('matf1', '1.178', LO, 'x', 'Antalet som använder båda programmen'),
    ('matf1', '1.369', LO, 'x', r'Lös ut \(x\)'),
    ('matf1', '1.206', LO, 'x', r'Lös ut \(x\)'),
    ('matf1', '1.473', FO, 'n^2', r'Multiplicera med 4 och samla termerna'),
    ('matf1', '2.192', LO, '11a', r'Dividera med 5 och lös ut \(a\)'),
    ('matf1', '2.193', FO, 'n^2', r'Termerna \(n\) och \(-n\) tar ut varandra'),
    ('matf1', '2.509', LO, 'x^2', 'Kvadrattermerna tar ut varandra'),
    ('matf1', '1.594', SI, '5!', 'Fem bokstäver med två dubbletter'),
    ('matf1', '2.688', LO, '11a', 'Subtrahera resten 3'),
    ('matf1', '2.688', LO, '18a', 'Subtrahera resten 20'),
    ('matf1', '4.634', SI, 'e^{rx}', r'Sätt in \(y=e^{rx}\) och \(y^{\prime\prime}=r^2e^{rx}\)'),
    ('matf1', '4.648', SI, 'A=6', r'Sätt in ansatsen i ekvationen'),
    ('mato2', '2.04', FO, '35x^4', 'Multiplicera koefficienterna'),
    ('mato2', '2.04', FO, '-3x^{-4}', 'Förenkla den andra termen'),
    ('mato2', '2.492', FO, '20x^4', 'Skriv potenserna som bråk och rötter'),
    ('mato2', '2.530', LO, '12-10t', r'Lös \(h^{\prime}(t)=0\)'),
    ('mato2', '2.01', DE, '3x^2', FORK.replace('f', 'f_a')), ('mato2', '2.96', DE, '3x^2', FORK), ('mato2', '2.202', DE, '3x^2', FORK.replace('f', 'f_a')),
    ('mato2', '2.226', DE, '3x^2', FORK), ('mato2', '2.651', DE, '3x^2', FORK),
    ('mato2', '3.177', LO, '2a', r'Arean ska vara \(\frac{10}{3}\)'),
    *[('mato2', u, FO, r'\frac', 'Dividera realdelen och imaginärdelen var för sig') for u in ('4.22', '4.35', '4.73', '4.99', '4.119', '4.192', '4.194')],
    ('mato2', '4.285', LO, r'\sqrt[4]', r'Lösningarna till \(z^4=81\) har beloppet 3'),
    ('mato2', '1.631', RA, '2', 'Två perioder med två lösningar i varje'),
    ('mato2', '1.686', BE, 'R', 'Kastlängden'),
    ('mato2', '4.590', LO, 'y^2', r'Kvadrera och lös ut \(y\)'),
    ('mato2', '1.735', RU, '0{,}84', r'Värdet av \(\sin^2x\)'),
    ('mato2', '4.714', RU, 'p(2)', r'Resten är \(p(2)\)'),
    ('mato2', '2.797', LO, r'\sqrt4', r'Dra roten ur \(x^2=4\)'),
    ('mato2', '4.730', BE, '1+2i', r'Halvera realdelen och imaginärdelen'),
    ('mato2', '3.561', RU, '0{,}9', 'Bredden bidrar med 2,5 och höjden med −1,6'),
    ('mato2', '1.766', RA, '6', 'Tre varv med två lösningar i varje'),
    ('mato2', '1.771', SI, 'T=', r'Sidorna är 5 m och 8 m, vinkeln \(30^\circ\)'),
    ('mato2', '4.738', SV, 'A=', 'Förenkla arean'),
    ('mato2', '4.743', SV, 'A=', 'Förenkla arean'),
    # samma rubrik två gånger i rad
    ('fy1', '8.4', OHM, 'I=', r'Ohms lag för totalströmmen: \(U=RI\)'),
    ('fy1', '8.4', OHM, 'U_p=', r'Ohms lag för spänningen över R₃: \(U=RI\)'),
    ('fy1', '8.18', OHM, 'öppen}}=', r'Ohms lag med öppen brytare: \(U=RI\)'),
    ('fy1', '8.18', OHM, 'sluten}}=', r'Ohms lag med sluten brytare: \(U=RI\)'),
    ('fy1', '8.52', OHM, 'I=', r'Ohms lag för totalströmmen: \(U=RI\)'),
    ('fy1', '8.52', OHM, 'U_p=', r'Ohms lag för spänningen över grenarna: \(U=RI\)'),
    ('fy1', '8.52', OHM, 'I_{23}=', r'Ohms lag för strömmen genom R₂ och R₃: \(U=RI\)'),
    ('fy1', '8.52', OHM, 'U_3=', r'Ohms lag för spänningen över R₃: \(U=RI\)'),
    ('fy1', '8.87', OHM, 'I_1=', r'Ohms lag för strömmen genom R₁: \(U=RI\)'),
    ('fy1', '8.87', OHM, 'I_2=', r'Ohms lag för strömmen genom R₂: \(U=RI\)'),
    ('fy1', '8.90', OHM, 'U_1=', r'Ohms lag för spänningen över R₁: \(U=RI\)'),
    ('fy1', '8.90', OHM, 'U_2=', r'Ohms lag för spänningen över R₂: \(U=RI\)'),
    ('fy1', '8.127', OHM, 'I=', r'Ohms lag för totalströmmen: \(U=RI\)'),
    ('fy1', '8.127', OHM, 'U=', r'Ohms lag för den ensamma resistorn: \(U=RI\)'),
    ('fy1', '8.252', OHM, 'I=', r'Ohms lag för totalströmmen: \(U=RI\)'),
    ('fy1', '8.252', OHM, 'U_p=', r'Ohms lag för parallellkopplingen: \(U=RI\)'),
    ('fy1', '8.133', OHM, 'I=', r'Ohms lag för totalströmmen: \(U=RI\)'),
    ('fy1', '8.133', OHM, 'U_1=', r'Ohms lag för spänningen över R₁: \(U=RI\)'),
    ('fy1', '8.134', OHM, 'U_p=', r'Ohms lag för parallellkopplingen: \(U=RI\)'),
    ('fy1', '8.134', OHM, 'I_2=', r'Ohms lag för strömmen genom R₂: \(U=RI\)'),
    ('fy1', '8.254', OHM, 'I=', r'Ohms lag för totalströmmen: \(U=RI\)'),
    ('fy1', '8.254', OHM, 'U_p=', r'Ohms lag för parallellkopplingen: \(U=RI\)'),
    ('fy1', '8.154', OHM, 'I=', r'Ohms lag för totalströmmen: \(U=RI\)'),
    ('fy1', '8.154', OHM, 'U_p=', r'Ohms lag för parallellkopplingen: \(U=RI\)'),
    ('fy1', '8.154', OHM, 'I_4=', r'Ohms lag för strömmen genom R₄: \(U=RI\)'),
    ('fy1', '8.256', OHM, 'I=', r'Ohms lag för totalströmmen: \(U=RI\)'),
    ('fy1', '8.256', OHM, 'U_p=', r'Ohms lag för parallellkopplingen: \(U=RI\)'),
    ('fy1', '8.256', OHM, 'I_2=', r'Ohms lag för strömmen genom R₂: \(U=RI\)'),
    ('fy1', '8.524', OHM, 'U=', r'Ohms lag med öppen brytare: \(U=RI\)'),
    ('fy1', '8.524', OHM, 'R_{', r'Ohms lag med sluten brytare: \(U=RI\)'),
    ('fy1', '8.526', OHM, 'I=', r'Ohms lag för totalströmmen: \(U=RI\)'),
    ('fy1', '8.526', OHM, 'U_V=', r'Ohms lag för spänningen som voltmetern visar: \(U=RI\)'),
    ('fy1', '8.529', OHM, 'vänster}}=', r'Ohms lag för vänster gren: \(U=RI\)'),
    ('fy1', '8.529', OHM, 'nedre}}=', r'Ohms lag för den nedre resistorn: \(U=RI\)'),
    ('fy1', '8.529', OHM, 'höger}}=', r'Ohms lag för höger gren: \(U=RI\)'),
    ('fy1', '8.601', PUI, 'I=', r'Effekten i L₁ ger strömmen: \(P=UI\)'),
    ('fy1', '8.601', PUI, 'P_2=', r'Effekten i L₂: \(P=UI\)'),
    ('fy1', '8.606', PUI, 'I=', r'Effekten i L₂ ger strömmen: \(P=UI\)'),
    ('fy1', '8.606', PUI, 'P_1=', r'Effekten i L₁: \(P=UI\)'),
    ('fy1', '2.306', r'Sträcka vid konstant fart: \(s=vt\)', '38t=32', r'Lika sträckor när Olle är ikapp: \(s=vt\)'),
    ('fy1', '2.317', r'Medelfart: \(v_m=\dfrac{s_{\mathrm{tot}}}{t_{\mathrm{tot}}}\)', 'v+u', r'Fart ena vägen: \(v=\dfrac{s}{t}\)'),
    ('fy1', '2.317', r'Medelfart: \(v_m=\dfrac{s_{\mathrm{tot}}}{t_{\mathrm{tot}}}\)', 'v-u', r'Fart andra vägen: \(v=\dfrac{s}{t}\)'),
    ('fy1', '8.658', r'Effekt i en resistor: \(P=\dfrac{U^2}{R}\)', 'låg}}=', r'Låg effekt: \(P=\dfrac{U^2}{R}\)'),
    ('fy1', '8.658', r'Effekt i en resistor: \(P=\dfrac{U^2}{R}\)', 'hög}}=', r'Hög effekt: \(P=\dfrac{U^2}{R}\)'),
]


def steg(m, byten, traff):
    li = m[0]
    for gammal, mark, ny in byten:
        a = f'<p class="facit-rubrik">{gammal}</p>'
        rest = li.split('</p>', 1)[-1]
        if a in li and mark in rest:
            traff.add((gammal, mark))
            return li.replace(a, f'<p class="facit-rubrik">{ny}</p>')
        if f'<p class="facit-rubrik">{ny}</p>' in li:
            traff.add((gammal, mark))
    return li


def main(skriv):
    K = {k: Kortbyte(k) for k in ('fy1', 'fy2', 'ma1', 'matf1', 'mato2')}
    per = {}
    for kurs, uid, *b in BYTEN:
        per.setdefault((kurs, uid), []).append(b)
    for (kurs, uid), byten in per.items():
        q = K[kurs].kopia(uid)
        for o in [q, *q.get('spelDelar', [])]:
            if not isinstance(o.get('s'), str):
                continue
            traff = set()
            o['s'] = re.sub(r'<li>[\s\S]*?</li>', lambda m: steg(m, byten, traff), o['s'])
            if o is q and len(traff) < len(byten):
                print('SAKNAS', kurs, uid, [b for b in byten if (b[0], b[1]) not in traff])
        K[kurs].byt(q)
    for k in K.values():
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
