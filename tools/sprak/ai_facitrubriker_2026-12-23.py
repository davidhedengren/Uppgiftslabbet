"""Allmänna facitrubriker byts mot rubriker för just steget (språkgranskning 2026-12-23).

Facitmallen kräver rubriker som beskriver vad som händer i steget, inte mallord. 72 steg i AI-banken hette bara ”Räkna”,
”Jämför”, ”Vägen”, ”Slutsats” eller ”Steg 4”. Varje steg identifieras med uppgift, gammal rubrik och början av stegets text,
och samma steg byts i huvudfacit och i delkortens facit. Bara rubriken ändras. Idempotent; torrkörning utan --skriv.
"""
import json
import os
import re
import sys

BANK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'uppgifterai.js')

STRYK = 'Stryk återvändsgränderna ur besöksordningen'
BAKAT = 'Följ föräldrarna bakåt från målet'
# (id, gammal rubrik, början av stegets text, ny rubrik)
NY = [
    ('0.49', 'Räkna', 'Det blir 7', 'Räkna överfärderna i båda riktningarna'),
    ('1.02', 'Vägen', 'A1 → B1', 'Vägen från A1 till målet D5'),
    ('1.18', 'Vägen', 'C1 → B1', 'Vägen med den första grannordningen'),
    ('1.18', 'Vägen', 'C1 → D1', 'Vägen med den andra grannordningen'),
    ('1.43', 'Vägen', 'A1 → B1', STRYK),
    ('1.53', 'Vägen', 'A1 → B1', STRYK),
    ('1.62', 'Vägen', 'A2 → B2', STRYK),
    ('1.63', 'Vägen', 'A1 → B1', STRYK),
    ('1.90', 'Vägen', 'D1 → E1', STRYK),
    ('1.45', 'Räkna', 'Bild, Lista', 'Dokumenten som står kvar i kön'),
    ('1.64', 'Räkna', 'F lades in', 'Uttagen till och med målet'),
    ('1.66', 'Räkna', 'Det är 9', 'Uttagen från S till och med H'),
    ('1.69', 'Räkna', '6 noder', 'Noderna som BFS tar ut till och med målet'),
    ('1.70', 'Räkna', '8 mappar', 'Mapparna till och med den med filen'),
    ('1.73', 'Vägen', 'S → A', 'Vägen som DFS hittar från S till G'),
    ('1.74', 'Räkna', '9 lägen', 'Lägena som besöks till och med M'),
    ('1.75', 'Räkna', '1 + 3 + 5', 'Lägg ihop noderna nivå för nivå'),
    ('1.76', 'Räkna', '8 noder', 'Noderna som besöks med vänster gren först'),
    ('1.76', 'Slutsats', 'DFS följer', 'Grenordningen avgör hur många noder DFS besöker'),
    ('1.99', 'Vägen', 'A1 → A2', 'Vägen med den första grannordningen'),
    ('1.99', 'Vägen', 'A1 → B1', 'Vägen med den andra grannordningen'),
    ('1.99', 'Jämför', 'Med olika', 'DFS beror på grannordningen, BFS gör det inte'),
    ('1.115', 'Vägen', 'B och F', 'Stryk återvändsgränderna B och F'),
    ('1.118', 'Vägen', 'D och E', 'Stryk återvändsgränden D och E'),
    ('1.131', 'Vägen', 'S → B → F', 'Vägen som DFS hittar till Q'),
    ('1.132', 'Jämför', 'Från vänster', 'Skillnaden mellan de två grenordningarna'),
    ('1.133', 'Slutsats', 'BFS måste', 'BFS behöver mer minne i breda träd'),
    ('1.134', 'Slutsats', 'När Q tas', 'Därför kan ingen kortare lösning finnas'),
    ('1.135', 'Räkna', '3 rum', 'Rummen som tas ut under tiden'),
    ('2.22', 'Jämför', 'Väg 1 kostar', 'Den billigaste av de tre vägarna'),
    ('2.31', 'Steg 4', 'I kön finns', 'Fjärde uttaget: lägst värde först'),
    ('2.33', 'Vägen', 'A2 → A3', BAKAT),
    ('2.41', 'Vägen', 'A1 → A2', BAKAT),
    ('2.43', 'Vägen', 'C1 → B1', BAKAT),
    ('2.54', 'Vägen', 'A1 → A2', BAKAT),
    ('2.74', 'Vägen', 'A1 → A2', BAKAT),
    ('2.46', 'Vägen', 'S → A → C', 'Vägen till M och vad den kostar'),
    ('2.52', 'Jämför', 'S → A → M', 'De två vägarna med två kanter'),
    ('2.52', 'Jämför', '6 är mindre', 'Vägen via både A och B är billigast'),
    ('2.77', 'Jämför', '10 − 7', 'Skillnaden mellan den direkta vägen och omvägen'),
    ('2.78', 'Jämför', 'Fågelvägen', 'h(n) jämfört med den verkliga vägen'),
    ('2.87', 'Vägen', 'Från A läggs', 'Girig bäst först går via A'),
    ('2.87', 'Vägen', 'S → B → C', 'A* går via B och C'),
    ('2.108', 'Slutsats', 'Därför kan', 'Girig bäst först kan hitta en dyrare väg, men måste inte'),
    ('2.117', 'Vägen', 'S → B → C', 'Vägen som A* hittar'),
    ('2.120', 'Vägen', 'S → A → M', 'Vägen som girig bäst först hittar'),
    ('2.120', 'Vägen', 'S → B → C', 'Vägen som A* hittar'),
    ('2.195', 'Räkna', '6 platser', 'Platserna som tas ut till och med sjukhuset'),
    ('2.198', 'Räkna', '2 gånger', 'Gångerna en kortare väg hittas'),
    ('2.199', 'Slutsats', 'En heuristik', 'En heuristik som överskattar kan ge fel väg'),
    ('2.201', 'Räkna', 'S, B, D', 'Platserna som tas ut till och med M'),
    ('2.204', 'Jämför', 'Vägen via A', 'Fler vägsträckor men kortare väg'),
    ('2.204', 'Slutsats', 'BFS hittar', 'BFS räknar vägsträckor, inte kilometer'),
    ('2.205', 'Slutsats', 'DFS följer', 'DFS ger ingen garanti för den kortaste vägen'),
    ('2.208', 'Jämför', 'S → A → B', 'Den snabbaste vägen genom nätet'),
    ('2.209', 'Jämför', 'S → A → M', 'Den billigaste vägen över broarna'),
    ('2.209', 'Slutsats', 'När broarna', 'Färst broar är inte alltid billigast'),
    ('2.210', 'Jämför', 'S → B → D', 'De andra vägarna tar längre tid'),
    ('2.213', 'Jämför', 'S → A → M', 'Den billigaste av de tre biljetterna'),
    ('2.215', 'Jämför', 'S → B → C', 'De andra vägarna tar längre tid'),
    ('2.215', 'Jämför', 'Den gamla', 'Den nya stigen slår den gamla vägen'),
    ('2.216', 'Jämför', 'Vägarna via C', 'Vägen via D slår de andra'),
    ('3.34', 'Räkna', 'L4: 1 löv', 'Löven som beskärs'),
    ('3.35', 'Räkna', 'L4, L7, L8', 'Löven som beskärs'),
    ('3.36', 'Räkna', 'L5, L7, L8', 'Löven som beskärs'),
    ('3.40', 'Räkna', 'L4: 1 av 8', 'Löven som beskärs'),
    ('3.41', 'Räkna', 'L4: 1 av 6', 'Löven som beskärs'),
    ('3.42', 'Räkna', 'L4: 1 av 12', 'Löven som beskärs'),
    ('3.51', 'Räkna', 'Bara B', 'MIN-noderna med ett värde på minst 5'),
    ('3.57', 'Jämför', 'A = 5', 'MAX i roten väljer A'),
    ('3.58', 'Jämför', 'A = 4', 'MIN i roten väljer A'),
    ('3.61', 'Räkna', 'L1, L2, L3', 'Löven som undersöks'),
]
# Omgång 11: fler allmänna rubriker (”Resten”, ”Antal”, ”Summera”, ”Lägg ihop”, ”Längden”, ”Billigast” …).
HJ = 'h(n) = radskillnad + kolumnskillnad'
NY += [
    ('0.01', 'Definitionen', 'En algoritm är', 'Vad en algoritm är'),
    ('0.07', 'Definitionen', 'En agent är', 'Vad en agent är'),
    ('0.65', 'Ordningen', 'B (lägg', 'Raderna i ordning för BFS'),
    ('0.65', 'Varför', 'Startnoden läggs in en', 'Varför BFS behöver den ordningen'),
    ('0.66', 'Ordningen', 'C (lägg', 'Raderna i ordning för DFS'),
    ('0.66', 'Varför', 'Startnoden läggs i', 'Varför DFS behöver den ordningen'),
    ('1.127', 'Ordningen', 'Noderna lades', 'Ordningen efter båda stackarna'),
    ('1.127', 'Varför', 'Varje stack', 'Två vändningar tar ut varandra'),
    ('1.91', 'Resten', 'H: 1 nod.', 'Noderna som aldrig tas ut'),
    ('1.92', 'Resten', '0 noder', 'Noderna som aldrig tas ut'),
    ('1.93', 'Resten', 'H, I, J', 'Noderna som aldrig tas ut'),
    ('1.94', 'Resten', 'B, E, F, H', 'Noderna som aldrig tas ut'),
    ('1.95', 'Resten', 'B, E, F:', 'Noderna som aldrig tas ut'),
    ('1.96', 'Resten', 'B, E, F, H, I, J', 'Noderna som aldrig tas ut'),
    ('1.108', 'Antal', '6 rum', 'Rummen som BFS undersöker'),
    ('1.108', 'Antal', '5 rum', 'Rummen som DFS undersöker'),
    ('2.118', 'Antal', '11 rutor', 'Rutorna som A* tar ut'),
    ('2.22', 'Summera', '3 + 3 + 1', 'Kostnaden för väg 1'),
    ('2.22', 'Summera', '3 + 3 + 3', 'Kostnaden för väg 3'),
    ('2.34', 'Summera', '4 + 3', 'Lägg ihop rutornas kostnader'),
    ('2.41', 'Kostnaden', 'Alla steg', 'Vägens kostnad, 1 per steg'),
    ('2.43', 'Kostnaden', 'Alla steg', 'Vägens kostnad, 1 per steg'),
    ('2.54', 'Kostnaden', 'Alla steg', 'Vägens kostnad, 1 per steg'),
    ('2.74', 'Kostnaden', 'Alla steg', 'Vägens kostnad, 1 per steg'),
    ('2.62', 'Summera', '4 + 1 + 2', 'Lägg ihop kanterna längs vägen'),
    ('2.77', 'Summera', '2 + 3 + 2', 'Lägg ihop kanterna på omvägen'),
    ('2.79', 'Summa', 'h(n) = 2 + 3', HJ),
    ('2.80', 'Summa', 'h(n) = 4 + 7', HJ),
    ('2.80', 'Summa', 'h(n) = 3 + 7', 'h(n) för rutan en rad närmare'),
    ('2.100', 'Övriga rutor', '4 rutor', 'Rutorna utan lera kostar 1 var'),
    ('2.101', 'Övriga rutor', '6 rutor', 'Rutorna utan lera kostar 1 var'),
    ('2.102', 'Övriga rutor', '3 rutor', 'Rutorna utan lera kostar 1 var'),
    ('2.103', 'Övriga rutor', '4 rutor', 'Rutorna utan lera kostar 1 var'),
    ('2.113', 'Skillnaden', '13 − 8', 'Den givna vägen minus den billigaste'),
    ('2.114', 'Skillnaden', '17 − 10', 'Den givna vägen minus den billigaste'),
    ('2.115', 'Skillnaden', '16 − 10', 'Den givna vägen minus den billigaste'),
    ('2.116', 'Skillnaden', '19 − 9', 'Den givna vägen minus den billigaste'),
    ('2.196', 'Skillnaden', '35 − 28', 'Den giriga vägen är längre'),
    ('2.203', 'Längden', 'S → A → M är', 'Längden på vägen som BFS hittar'),
    ('2.203', 'Längden', '10 + 11 + 12', 'Längden på vägen som DFS hittar'),
    ('2.204', 'Längden', '2 · 4', 'Längden på karta 1'),
    ('2.204', 'Längden', '3 + 12', 'Längden på karta 2'),
    ('2.205', 'Längden', '10 + 9 + 9', 'Längden med bokstavsordning'),
    ('2.205', 'Längden', '9 + 9 + 8', 'Längden med omvänd bokstavsordning'),
    ('2.207', 'Väg 2', '4 + 3 + 5', 'Väg 2 förbrukar minst'),
    ('2.207', 'Skillnaden', '15 − 12', 'Väg 1 minus väg 2'),
    ('2.211', 'Lägg ihop', '30 + 35', 'Batteriet på vägen S → A → M'),
    ('2.211', 'Vägarna', 'S → A → M:', 'Batteriet på varje väg'),
    ('2.211', 'Minst', 'S → B → C', 'Vägen som använder minst batteri'),
    ('2.211', 'Kvar', 'Drönaren började', 'Det som är kvar av batteriet'),
    ('2.212', 'Billigast', 'S → B → M kostar', 'Den billigaste vägen före fällan'),
    ('2.212', 'Billigast nu', 'S → B → C', 'Den billigaste vägen med fällan'),
    ('2.214', 'Billigast', '14 liter', 'Den billigaste vägen till M'),
    ('2.215', 'Lägg ihop', '9 + 14', 'Tiden för S → A → M'),
    ('2.216', 'Lägg ihop', '5 + 6 + 8', 'Tiden för S → A → C → M'),
    ('2.217', 'Lägg ihop', '40 + 30', 'Priset för S → A → M'),
    ('2.217', 'Billigast', 'S → B → A', 'Den billigaste vägen går via B och A'),
    ('4.109', 'Lägg ihop', '0 + 0 + 5', 'Lägg ihop de tre utdata'),
]
GAMLA = ('Räkna', 'Jämför', 'Vägen', 'Slutsats', 'Steg 4', 'Resten', 'Antal', 'Summera', 'Summa', 'Kostnaden',
         'Övriga rutor', 'Skillnaden', 'Längden', 'Lägg ihop', 'Billigast', 'Definitionen', 'Ordningen', 'Varför',
         'Vägarna', 'Minst', 'Kvar')


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    U = {u['id']: u for u in bank}
    for u in bank:  # 1.91: ”1 noder” blir ”1 nod”.
        for o in [u] + u.get('spelDelar', []):
            if isinstance(o.get('s'), str):
                o['s'] = o['s'].replace('<p>H: 1 noder.</p>', '<p>H: 1 nod.</p>')
    for id_, gammal, borjan, ny in NY:
        u = U[id_]
        g = f'<p class="facit-rubrik">{gammal}</p><p>{borjan}'
        n = f'<p class="facit-rubrik">{ny}</p><p>{borjan}'
        assert g in u['s'] or n in u['s'], (id_, gammal, borjan)
        for o in [u] + u.get('spelDelar', []):
            if isinstance(o.get('s'), str):
                o['s'] = o['s'].replace(g, n)
    kvar = [(u['id'], k) for u in bank for o in [u] + u.get('spelDelar', []) for k in GAMLA
            if f'<p class="facit-rubrik">{k}</p>' in (o.get('s') or '')]
    assert not kvar, kvar
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    print(f'{len(NY)} facitsteg. Ändrad: {ut != src}')
    if '--skriv' in sys.argv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
