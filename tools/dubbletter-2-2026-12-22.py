#!/usr/bin/env python3
"""Kvalitetslyftet omgång 43: kort med samma situation och samma tal som ett annat kort får egna tal och ofta ett eget sammanhang.
python -X utf8 tools/dubbletter-2-2026-12-22.py [--skriv]
Varje kort byts bara om den gamla texten (märket) finns kvar, så skriptet är idempotent."""
import json
import re
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def ga(v, f):
    if isinstance(v, str):
        return f(v)
    if isinstance(v, list):
        return [ga(x, f) for x in v]
    if isinstance(v, dict):
        return {k: ga(x, f) for k, x in v.items()}
    return v


# (bank, id): (märke i frågan, [(gammalt, nytt)], {fält: nytt värde})
B = {
    ('fy1', '5.85'): ('10 kg rullar med farten 2,5', [
        ('massan 10 kg', 'massan 8,0 kg'), ('farten 2,5 m/s', 'farten 3,0 m/s'), ('massan 5,0 kg', 'massan 4,0 kg'), ('farten 3,2 m/s', 'farten 3,5 m/s'),
        (r'10\cdot2{,}5=10u_1+5{,}0\cdot3{,}2', r'8{,}0\cdot3{,}0=8{,}0u_1+4{,}0\cdot3{,}5'), (r'\frac{25-16}{10}=0{,}90', r'\frac{24-14}{8{,}0}=1{,}25'),
        ('0,90 m/s', '1,25 m/s'), (r'\frac{10\cdot2{,}5^2}{2}=31{,}25', r'\frac{8{,}0\cdot3{,}0^2}{2}=36'),
        (r'\frac{10\cdot0{,}90^2}{2}+\frac{5{,}0\cdot3{,}2^2}{2}=29{,}65', r'\frac{8{,}0\cdot1{,}25^2}{2}+\frac{4{,}0\cdot3{,}5^2}{2}=30{,}75'),
        ('31,25 J', '36 J'), ('29,65 J', '30,75 J'), (r'31{,}25-29{,}65=1{,}60', r'36-30{,}75=5{,}25'), ('1,60 J', '5,25 J')], {}),
    ('fy1', '5.629'): ('2,0 kg och rullar med ', [
        ('väger 2,0 kg', 'väger 1,5 kg'), ('med 3,0 m/s mot vagn B. ', 'med 2,0 m/s mot vagn B. '), ('väger 4,0 kg', 'väger 2,5 kg'),
        ('Vagn A på 2,0 kg rör sig åt höger med 3,0 m/s mot vagn B på 4,0 kg', 'Vagn A på 1,5 kg rör sig åt höger med 2,0 m/s mot vagn B på 2,5 kg'),
        ('>A 2,0 kg<', '>A 1,5 kg<'), ('>3,0 m/s<', '>2,0 m/s<'), ('>B 4,0 kg<', '>B 2,5 kg<'),
        (r'2{,}0\cdot3{,}0=6{,}0', r'1{,}5\cdot2{,}0=3{,}0'), ('6,0 kg', '3,0 kg')], {'rättSvar': 3}),
    ('fy1', '5.521'): ('10 m lång och 20 m bred', [
        ('10 m lång och 20 m bred', '24 m lång och 15 m bred'), ('0,50 m bred', '0,45 m bred'), ('kraften 15 N', 'kraften 20 N'), ('ytterligare 60 m', 'ytterligare 70 m'),
        (r'\frac{10\cdot20}{0{,}50}=400', r'\frac{24\cdot15}{0{,}45}=800'), (r'+60\ \mathrm m\)', r'+70\ \mathrm m\)'), ('400+60=460', '800+70=870'),
        (r'15\cdot460=6900', r'20\cdot870=17\,400'), ('6900 J', '17 400 J')], {'rättSvar': 17400}),
    ('fy1', '5.528'): ('Greger', [
        ('Greger lyfter en skivstång med massan 72 kg 65 cm', 'Selma lyfter en skivstång med massan 40 kg 55 cm'), ('Sedan sänker han', 'Sedan sänker hon'), ('när han sänker', 'när hon sänker'),
        ('Greger', 'Selma'), (r'72\cdot9{,}82\approx707', r'40\cdot9{,}82\approx393'), (r'72\cdot9{,}82=707{,}04', r'40\cdot9{,}82=392{,}8'), ('707 N', '393 N'),
        ('65 cm = 0,65 m', '55 cm = 0,55 m'), ('65 cm', '55 cm'), (r'707{,}04\cdot0{,}65\approx460', r'392{,}8\cdot0{,}55\approx216'),
        (r'707{,}04\cdot0{,}65\cdot(-1)\approx-460', r'392{,}8\cdot0{,}55\cdot(-1)\approx-216'), ('460 J', '216 J')], {'rättSvar': [392.8, 216.04, -216.04]}),
    ('fy1', '5.532'): ('En låda med massan 150 kg', [
        ('En låda med massan 150 kg ska upp 1,00 m. Den kan', 'Ett kylskåp med massan 85 kg ska upp på ett flak 0,80 m över marken. Det kan'), ('en 5,00 m lång ramp', 'en 3,20 m lång ramp'),
        ('Lådan', 'Kylskåpet'), ('lådans', 'kylskåpets'), ('lådan', 'kylskåpet'), ('Hur högt ska den', 'Hur högt ska det'),
        (r'150\cdot9{,}82\cdot1{,}00=1473', r'85\cdot9{,}82\cdot0{,}80\approx668'), ('1473 J', '668 J'), (r'\frac{1{,}00}{5{,}00}=0{,}20', r'\frac{0{,}80}{3{,}20}=0{,}25'),
        (r'\theta\approx11{,}5', r'\theta\approx14{,}5'), ('11,5°', '14,5°'), (r'150\cdot9{,}82\cdot\frac{1{,}00}{5{,}00}=294{,}6', r'85\cdot9{,}82\cdot\frac{0{,}80}{3{,}20}\approx209'),
        ('295 N', '209 N'), ('triangeln är 5,00 m? Vilken är 1,00 m', 'triangeln är 3,20 m? Vilken är 0,80 m')], {'rättSvar': [667.76, 14.477512185929925, 208.675, 667.76], 'tolerans': [2.5, 0.05, 0.5, 2.5]}),
    ('fy1', '5.544'): ('Petra', [
        ('Petra och hennes cykel har tillsammans massan 72 kg', 'Nils och hans cykel har tillsammans massan 88 kg'), ('Hon cyklar', 'Han cyklar'), ('Hon rullar', 'Han rullar'), ('Hon har', 'Han har'),
        ('har hon efter 180 m', 'har han efter 160 m'), ('rullar 180 m', 'rullar 160 m'), ('Petra på 180 m väg', 'Nils på 160 m väg'), ('Petra', 'Nils'), ('2 m för varje 21 m', '3 m för varje 40 m'),
        ('kraft på 25 N', 'kraft på 20 N'), ('konstanta farten 5,0 m/s', 'konstanta farten 4,0 m/s'), ('farten 5,0 m/s i början', 'farten 3,0 m/s i början'),
        (r'\sin\alpha=2/21', r'\sin\alpha=3/40'), ('2 m per 21 m', '3 m per 40 m'), (r'72\cdot9{,}82\cdot\frac{2}{21}+25\approx92{,}34', r'88\cdot9{,}82\cdot\frac{3}{40}+20\approx84{,}81'),
        (r'92{,}34\cdot5{,}0\approx462', r'84{,}81\cdot4{,}0\approx339'), ('462 W', '339 W'), (r'\(\frac{180\cdot2}{21}\approx17{,}14\) m', r'\(\frac{160\cdot3}{40}=12\) m'),
        (r'\frac{72\cdot5{,}0^2}{2}+72\cdot9{,}82\cdot17{,}143-25\cdot180\approx8521', r'\frac{88\cdot3{,}0^2}{2}+88\cdot9{,}82\cdot12-20\cdot160\approx7566'),
        (r'\frac{2\cdot8521}{72}}\approx15{,}4', r'\frac{2\cdot7566}{88}}\approx13{,}1'), ('15,4 m/s', '13,1 m/s')], {'rättSvar': [339.248, 13.113074668922133]}),
    ('fy1', '5.546'): ('1230 kg', [
        ('En bil med massan 1230 kg kör 615 m', 'En skåpbil med massan 2100 kg kör 450 m'), (r'\theta=0{,}225', r'\theta=0{,}105'), ('från 6,0 m/s till 20 m/s', 'från 8,0 m/s till 18 m/s'),
        ('kraft på 400 N', 'kraft på 550 N'), ('En bilmotor uträttar arbetet 2,1 MJ på 50 s', 'En skåpbils motor uträttar arbetet 1,5 MJ på 40 s'), ('är 2,1 MJ', 'är 1,5 MJ'),
        ('stiger bilen', 'stiger skåpbilen'), (r'\frac{0{,}225}{1{,}025}\approx0{,}2195', r'\frac{0{,}105}{1{,}0055}\approx0{,}10443'), (r'615\cdot0{,}2195=135\ ', r'450\cdot0{,}10443\approx46{,}99\ '),
        (r'\frac{1230(20^2-6{,}0^2)}{2}=223\,860', r'\frac{2100(18^2-8{,}0^2)}{2}=273\,000'), (r'1230\cdot9{,}82\cdot135\approx1\,630\,611', r'2100\cdot9{,}82\cdot46{,}99\approx969\,000'),
        (r'400\cdot615=246\,000', r'550\cdot450=247\,500'), (r'W\approx2{,}10\cdot10^6', r'W\approx1{,}49\cdot10^6'), (r'2{,}10\cdot10^{6}', r'1{,}49\cdot10^{6}'),
        (r'\frac{2{,}1\cdot10^6}{50}=42\,000', r'\frac{1{,}5\cdot10^6}{40}=37\,500'), (r'4{,}20\cdot10^{4}', r'3{,}75\cdot10^{4}')], {'rättSvar': [1489562, 37500]}),
    ('fy1', '5.530'): ('En vagn med massan 18 kg', [
        ('En vagn med massan 18 kg', 'En lastad pulka med massan 24 kg'), ('26 m uppför en backe som lutar 20°', '35 m uppför en backe som lutar 15°'), ('bromsar vagnen med 40 N', 'bromsar pulkan med 30 N'),
        ('drar vagnen', 'drar pulkan'), ('Hur långt dras vagnen', 'Hur långt dras pulkan'), ('backen lutar 20°', 'backen lutar 15°'), (r'18\cdot9{,}82\sin20^\circ\approx60{,}5\ ', r'24\cdot9{,}82\sin15^\circ\approx61{,}0\ '),
        (r'18\cdot9{,}82\sin20^\circ\approx60{,}455', r'24\cdot9{,}82\sin15^\circ\approx60{,}998'), ('60,5 N', '61,0 N'), (r'60{,}455\cdot26\approx1570', r'60{,}998\cdot35\approx2130'), ('1570 J', '2130 J'),
        (r'60{,}455+40=100{,}455', r'60{,}998+30=90{,}998'), (r'100{,}455\cdot26\approx2610', r'90{,}998\cdot35\approx3180'), ('2610 J', '3180 J')], {'rättSvar': [60.99847254976209, 2134.9465392416732, 3184.946539241673]}),
    ('fy1', '5.531'): ('En låda med massan 15 kg', [
        ('En låda med massan 15 kg glider 1,20 m nedför en ramp som lutar 28°', 'En resväska med massan 20 kg glider 2,40 m nedför en ramp som lutar 25°'), ('Friktionstalet är 0,25', 'Friktionstalet är 0,30'),
        ('Lådan', 'Resväskan'), ('lådan', 'resväskan'), (r'0{,}25\cdot15\cdot9{,}82\cos28^\circ\approx32{,}5', r'0{,}30\cdot20\cdot9{,}82\cos25^\circ\approx53{,}4'),
        (r'32{,}5\cdot1{,}20\approx39{,}0', r'53{,}4\cdot2{,}40\approx128'), ('39,0 J', '128 J'), (r'15\cdot9{,}82\cdot1{,}20\sin28^\circ\approx83{,}0', r'20\cdot9{,}82\cdot2{,}40\sin25^\circ\approx199'), ('83,0 J', '199 J')],
        {'rättSvar': [128.1591715492786, 199.2053438540961], 'tolerans': [0.7, 0.7]}),
    ('fy1', '5.540'): ('1,5 ton kör', [
        ('En bil med massan 1,5 ton kör uppför en backe i 1,0 minut', 'En skåpbil med massan 2,2 ton kör uppför en backe i 1,5 minuter'), ('medeleffekt är 13 kW, och bilens fart ökar från 7,0 m/s till 24 m/s', 'medeleffekt är 18 kW, och skåpbilens fart ökar från 10 m/s till 22 m/s'),
        ('80 kJ', '150 kJ'), ('kommer bilen', 'kommer skåpbilen'), ('på en minut', 'på 1,5 minuter'), (r'13\,000\cdot60=780\,000', r'18\,000\cdot90=1\,620\,000'), (r'\frac{1500(24^2-7{,}0^2)}{2}=395\,250', r'\frac{2200(22^2-10^2)}{2}=422\,400'),
        (r'780\,000-395\,250-80\,000=304\,750', r'1\,620\,000-422\,400-150\,000=1\,047\,600'), (r'\frac{304\,750}{1500\cdot9{,}82}\approx20{,}7', r'\frac{1\,047\,600}{2200\cdot9{,}82}\approx48{,}5'), ('20,7 m', '48,5 m')], {'rättSvar': 48.49102018144788}),
    ('fy1', '5.534'): ('En kloss med massan 5,0 kg', [
        ('En kloss med massan 5,0 kg dras 4,5 m', 'En låda med massan 12 kg dras 6,0 m'), ('kraften 40 N, riktad 30°', 'kraften 50 N, riktad 25°'), ('Friktionstalet är 0,25', 'Friktionstalet är 0,20'),
        ('klossen', 'lådan'), (r'40\cdot4{,}5\cos30^\circ\approx156', r'50\cdot6{,}0\cos25^\circ\approx272'), ('156 J', '272 J'), (r'5{,}0\cdot9{,}82-40\sin30^\circ=29{,}1', r'12\cdot9{,}82-50\sin25^\circ\approx96{,}7'),
        (r'0{,}25\cdot29{,}1\cdot4{,}5\approx32{,}7', r'0{,}20\cdot96{,}7\cdot6{,}0\approx116'), ('32,7 J', '116 J')], {'rättSvar': [271.89233611099496, 116.05090429555804], 'tolerans': [0.7, 0.5]}),
    ('fy1', '5.545'): ('En låda med massan 2,0 kg', [
        ('En låda med massan 2,0 kg', 'En kartong med massan 3,0 kg'), ('plan som lutar 30°', 'plan som lutar 20°'), ('Dragkraften är 49 N', 'Dragkraften är 45 N'), ('Friktionstalet är 0,50', 'Friktionstalet är 0,30'),
        ('Lådan har farten 10 m/s', 'Kartongen har farten 2,0 m/s'), ('har lådan efter 4,0 m', 'har kartongen efter 5,0 m'), ('på 4,0 m', 'på 5,0 m'), (r'49\cdot4{,}0=196', r'45\cdot5{,}0=225'),
        (r'mgs\sin30^\circ=2{,}0\cdot9{,}82\cdot4{,}0\cdot0{,}5=39{,}28', r'mgs\sin20^\circ=3{,}0\cdot9{,}82\cdot5{,}0\cdot\sin20^\circ\approx50{,}38'), (r'\mu mg\cos30^\circ\cdot s\approx34{,}02', r'\mu mg\cos20^\circ\cdot s\approx41{,}53'),
        (r'100+196-39{,}28-34{,}02\approx222{,}7', r'\frac{3{,}0\cdot2{,}0^2}{2}+225-50{,}38-41{,}53\approx139{,}1'), (r'\frac{2\cdot222{,}7}{2{,}0}}\approx14{,}9', r'\frac{2\cdot139{,}1}{3{,}0}}\approx9{,}63'), ('14,9 m/s', '9,63 m/s')], {'rättSvar': 9.62965613701063}),
    ('fy1', '5.547'): ('Ett föremål med massan 5,0 kg', [
        ('Ett föremål med massan 5,0 kg dras 7,0 m över ett golv med en kraft på 47 N', 'En låda med massan 8,0 kg dras 5,0 m över ett golv med en vågrät kraft på 62 N'), ('Friktionstalet är 0,50. Efter 7,0 m har föremålet fyra gånger', 'Friktionstalet är 0,40. Efter 5,0 m har lådan tre gånger'),
        ('hade föremålet', 'hade lådan'), ('blir fyra gånger', 'blir tre gånger'), (r'0{,}50\cdot5{,}0\cdot9{,}82=24{,}55', r'0{,}40\cdot8{,}0\cdot9{,}82\approx31{,}42'), (r'med \(v=4v_0\)', r'med \(v=3v_0\)'),
        (r'(47-24{,}55)\cdot7{,}0=\frac{5{,}0\left((4v_0)^2-v_0^2\right)}{2}=37{,}5v_0^2', r'(62-31{,}42)\cdot5{,}0=\frac{8{,}0\left((3v_0)^2-v_0^2\right)}{2}=32v_0^2'), (r'\frac{157{,}15}{37{,}5}}\approx2{,}05', r'\frac{152{,}9}{32}}\approx2{,}19'), ('2,05 m/s', '2,19 m/s')], {'rättSvar': 2.1857492994394394}),
    ('fy1', '5.550'): ('En låda med massan 120 kg', [
        ('En låda med massan 120 kg', 'En tunna med massan 80 kg'), ('kraften 1,5 kN', 'kraften 900 N'), ('Friktionskraften är 180 N', 'Friktionskraften är 120 N'), ('Lådan har farten 5,0 m/s', 'Tunnan har farten 4,0 m/s'), ('har lådan efter 10 m', 'har tunnan efter 12 m'),
        ('planet är 1500 cos α', 'planet är 900 cos α'), (r'1500\cdot0{,}8\cdot10=12\,000', r'900\cdot0{,}8\cdot12=8640'), (r'120\cdot9{,}82\cdot10\cdot0{,}6=7070{,}4', r'80\cdot9{,}82\cdot12\cdot0{,}6\approx5656'), (r'180\cdot10=1800', r'120\cdot12=1440'),
        (r'1500+12\,000-7070{,}4-1800\approx4630', r'\frac{80\cdot4{,}0^2}{2}+8640-5656-1440=2184'), (r'\frac{2\cdot4630}{120}}\approx8{,}78', r'\frac{2\cdot2184}{80}}\approx7{,}39'), ('8,78 m/s', '7,39 m/s')], {'rättSvar': 7.388639928972042}),
    ('fy1', '9.396'): ('järn-56', [
        ('järn-56 har 26 protoner, 30 neutroner och atommassan 55,9349363 u', 'nickel-58 har 28 protoner, 30 neutroner och atommassan 57,9353429 u'), (r'26\cdot1{,}0078250+30\cdot1{,}0086649=56{,}4633970', r'28\cdot1{,}0078250+30\cdot1{,}0086649=58{,}4790470'),
        (r'56{,}4633970-55{,}9349363=0{,}5284607', r'58{,}4790470-57{,}9353429=0{,}5437041'), (r'0{,}5284607\cdot931{,}49\approx492{,}3', r'0{,}5437041\cdot931{,}49\approx506{,}5'), (r'\frac{492{,}3}{56}\approx8{,}79', r'\frac{506{,}5}{58}\approx8{,}73'), ('8,79 MeV', '8,73 MeV')],
        {'rättSvar': 8.731981588086196, 'tolerans': 0.21829953970215}),
    ('fy1', '8.844'): (r'5{,}0\cdot10^{12}', [(r'5{,}0\cdot10^{12}\cdot1{,}602\cdot10^{-19}\approx-8{,}0\cdot10^{-7}\ \mathrm C=-0{,}80', r'3{,}0\cdot10^{13}\cdot1{,}602\cdot10^{-19}\approx-4{,}8\cdot10^{-6}\ \mathrm C=-4{,}8'), (r'5{,}0\cdot10^{12}', r'3{,}0\cdot10^{13}'), ('−0,80 µC', '−4,8 µC')],
        {'rättSvar': -4.806, 'tolerans': 0.04806}),
    ('fy1', '5.846'): ('2,0 kg rullar med farten 3,0', [
        ('massan 2,0 kg rullar med farten 3,0 m/s', 'massan 4,0 kg rullar med farten 1,5 m/s'), ('massan 1,0 kg', 'massan 2,0 kg'), (r'\(m_1=2{,}0\) kg, \(v_1=3{,}0\) m/s, \(m_2=1{,}0\) kg', r'\(m_1=4{,}0\) kg, \(v_1=1{,}5\) m/s, \(m_2=2{,}0\) kg'),
        (r"2{,}0\cdot3{,}0=3{,}0\cdot v'", r"4{,}0\cdot1{,}5=6{,}0\cdot v'"), (r"v'=2{,}0", r"v'=1{,}0"), (r'\dfrac{2{,}0\cdot3{,}0^2}{2}\ \text{J}=9{,}0', r'\dfrac{4{,}0\cdot1{,}5^2}{2}\ \text{J}=4{,}5'), (r'\dfrac{3{,}0\cdot2{,}0^2}{2}\ \text{J}=6{,}0', r'\dfrac{6{,}0\cdot1{,}0^2}{2}\ \text{J}=3{,}0'),
        (r'9{,}0\ \text{J}-6{,}0\ \text{J}=3{,}0', r'4{,}5\ \text{J}-3{,}0\ \text{J}=1{,}5'), ('3,0 J', '1,5 J')], {'rättSvar': 1.5, 'tolerans': 0.015}),
    ('fy1', '9.842'): ('Torium-232', [
        ('Torium-232 (atomnummer 90)', 'Uran-235 (atomnummer 92)'), ('bly-208', 'bly-207'), (r'\dfrac{232-208}{4}=6', r'\dfrac{235-207}{4}=7'), ('efter sex alfasönderfall', 'efter sju alfasönderfall'), (r'90-6\cdot2=78', r'92-7\cdot2=78'), ('sker 6 alfasönderfall', 'sker 7 alfasönderfall')], {'rättSvar': [7, 4]}),
    ('fy1', '9.833'): ('500 MW', [('500 MW', '2,0 GW'), (r'500\ \text{MW}=5{,}00\cdot10^8', r'2{,}0\ \text{GW}=2{,}0\cdot10^9'), (r'\dfrac{5{,}00\cdot10^8', r'\dfrac{2{,}0\cdot10^9'), (r'1{,}8\cdot10^{20}', r'7{,}1\cdot10^{20}')],
                       {'rättSvar': 2e9 / (17.6e6 * 1.602e-19), 'tolerans': 7.1e18}),
    ('fy2', '2.512'): ('perioden 2,0 s', [('perioden 2,0 s', 'perioden 1,6 s'), ('40 cm/s', '60 cm/s'), (r'T=2{,}0', r'T=1{,}6'), (r'40\ \mathrm{cm/s}=0{,}40', r'60\ \mathrm{cm/s}=0{,}60'),
        (r'\frac{2\pi}{2{,}0}=\pi\ ', r'\frac{2\pi}{1{,}6}\approx3{,}93\ '), (r'\frac{0{,}40}{\pi}\approx0{,}13', r'\frac{0{,}60}{3{,}93}\approx0{,}15'), ('0,13 m', '0,15 m')], {'rättSvar': 0.6 * 1.6 / 6.283185307179586, 'tolerans': 0.0061}),
    ('ma1', '1.1020'): ('samma tal', [
        ('Vid vilken temperatur visar en Celsius- och en Fahrenheittermometer samma tal?', 'Vid vilken temperatur i grader Celsius är talet på Fahrenheittermometern dubbelt så stort som talet på Celsiustermometern?'),
        (r'Samma tal betyder \(F=C\): ersätt \(F\) med \(C\)', r'Dubbelt så stort betyder \(F=2C\): ersätt \(F\) med \(2C\)'), (r'\[C=1{,}8C+32\]', r'\[2C=1{,}8C+32\]'), (r'-0{,}8C=32', r'0{,}2C=32'), (r'Dela med \(-0{,}8\)', r'Dela med \(0{,}2\)'), ('C=-40', 'C=160'),
        (r'\(1{,}8\cdot(-40)+32=-72+32=-40\)', r'\(1{,}8\cdot160+32=288+32=320=2\cdot160\)'), (r'\(-40\) grader', r'\(160\) °C'), ('Vad betyder det att båda termometrarna visar samma tal? Ersätt F med C.', 'Hur skriver du med F och C att det ena talet är dubbelt så stort som det andra? Vad kan du då sätta in i stället för F?')], {'rättSvar': 160}),
    ('ma1', '2.691'): ('En taxiresa', [
        ('En taxiresa kostar 40 kr i grundavgift och 12 kr per kilometer', 'Att hyra en elsparkcykel kostar 15 kr i startavgift och 4 kr per minut'), (r'för \(x\) km?', r'för \(x\) minuter?'),
        ('Pröva en resa på 2 km', 'Pröva en tur på 2 minuter'), ('grundavgiften och de två kilometrarna', 'startavgiften och de två minuterna'), ('Grundavgift 40 kr och 12 kr per kilometer', 'Startavgift 15 kr och 4 kr per minut'), ('Startavgiften är 40 kr. Varje kilometer kostar ytterligare 12 kr', 'Startavgiften är 15 kr. Varje minut kostar ytterligare 4 kr'),
        ('y=12x+40', 'y=4x+15'), (r'\(y=40\)', r'\(y=15\)'), (r'\(y=52\)', r'\(y=19\)'), ('y=40x+12', 'y=15x+4'), (r'\(y=12\)', r'\(y=4\)'), (r'\(y=12x\)', r'\(y=4x\)'), ('y=x+52', 'y=x+19'), ('Rätt värde är 40', 'Rätt värde är 15')], {}),
    ('ma1', '2.692'): ('Ett ljus', [
        ('Ett ljus är 20 cm långt. När det brinner minskar längden med 1,5 cm per timme', 'En tank innehåller 90 liter vatten. När kranen öppnas minskar volymen med 4 liter per minut'), (r'längden \(y\) cm efter \(x\) timmar medan ljuset brinner', r'volymen \(y\) liter efter \(x\) minuter medan vattnet rinner ut'),
        ('Hur långt är ljuset efter två timmar', 'Hur mycket vatten är kvar efter två minuter'), ('Ljuset börjar på 20 cm och blir 1,5 cm kortare per timme', 'Volymen börjar på 90 liter och minskar med 4 liter per minut'),
        (r'Ljuset är 20 cm från början. Efter två timmar är det \(20-3=17\) cm långt.', r'Tanken innehåller 90 liter från början. Efter två minuter är \(90-8=82\) liter kvar.'), ('y=-1{,}5x+20', 'y=-4x+90'), (r'\(y=20\)', r'\(y=90\)'), (r'\(y=17\)', r'\(y=82\)'),
        (r'\(y=1{,}5x+20\)', r'\(y=4x+90\)'), (r'\(y=23\)', r'\(y=98\)'), (r'\(y=-x+20\)', r'\(y=-x+90\)'), (r'\(y=18\)', r'\(y=88\)'), (r'\(y=-1{,}5x\)', r'\(y=-4x\)'), ('Rätt värde är 17', 'Rätt värde är 82'), ('Rätt värde är 20', 'Rätt värde är 90')], {}),
    ('mato1', '3.989'): (r'20+4t-0{,}5t^2', [(r'20+4t-0{,}5t^2', r'18+3t-0{,}25t^2'), ('klockan 9', 'klockan 10'), ("T'(t)=4-t", "T'(t)=3-0{,}5t"), (r'Vid \(t=1\)', r'Vid \(t=2\)'), (r"T'(1)=3\ ^\circ\text{C/min}", r"T'(2)=3-0{,}5\cdot2=2\ ^\circ\text{C/h}"), ('3 °C per timme', '2 °C per timme')], {'rättSvar': 2}),
    ('mato1', '3.300'): ('30 cm × 20 cm', [
        ('30 cm × 20 cm', '24 cm × 15 cm'), (r'\(30-2x\) och \(20-2x\)', r'\(24-2x\) och \(15-2x\)'), (r'x(30-2x)(20-2x)=4x^3-100x^2+600x', r'x(24-2x)(15-2x)=4x^3-78x^2+360x'), (r'0\lt x\lt10', r'0\lt x\lt7{,}5'), (r'12x^2-200x+600', r'12x^2-156x+360'),
        (r'x^2-\frac{50}{3}x+50=0', r'x^2-13x+30=0'), (r'x=\frac{25}{3}\pm\sqrt{\frac{625}{9}-50}=\frac{25}{3}\pm\sqrt{\frac{175}{9}}', r'x=\frac{13}{2}\pm\sqrt{\frac{169}{4}-30}=\frac{13}{2}\pm\frac72'),
        (r'Det ger \(x\approx3{,}92\) och \(x\approx12{,}7\). Bara \(x\approx3{,}92\) ligger', r'Det ger \(x=3\) och \(x=10\). Bara \(x=3\) ligger'), ("V''(x)=24x-200", "V''(x)=24x-156"), (r"V''(3{,}92)=24\cdot3{,}92-200\approx-106", r"V''(3)=24\cdot3-156=-84"),
        (r'V(3{,}92)\approx1056', r'V(3)=3\cdot18\cdot9=486'), (r'cirka 1056 cm³, när \(x\approx3{,}92\) cm', r'486 cm³, när \(x=3\) cm'), ('>30 cm<', '>24 cm<'), ('>20 cm<', '>15 cm<'),
        ('width="240" height="160"', 'width="240" height="150"'), ('x="85" y="161"', 'x="85" y="151"'), ('x="291" y="161"', 'x="291" y="151"'), ('x="205" y="218"', 'x="205" y="208"'), ('x="75" y="120"', 'x="75" y="115"')], {}),
    ('fy2', '2.516'): ('symaskinsnål', [
        ('En symaskinsnål rör sig harmoniskt mellan två vändlägen 8,4 mm från varandra och gör 24 stygn på 9,0 s. Hur stor är nålens största fart?', 'Bladet i en sticksåg rör sig harmoniskt mellan två vändlägen 20 mm från varandra och gör 45 svängningar på 1,5 s. Hur stor är bladets största fart?'),
        (r'\frac{8{,}4}{2}\ \mathrm{mm}=4{,}2\ \mathrm{mm}', r'\frac{20}{2}\ \mathrm{mm}=10\ \mathrm{mm}'), (r'\frac{24}{9{,}0}\approx2{,}67', r'\frac{45}{1{,}5}=30'), (r'2\pi\cdot2{,}67\cdot0{,}0042\approx0{,}070', r'2\pi\cdot30\cdot0{,}010\approx1{,}9'), ('0,070 m/s', '1,9 m/s'),
        ('Hur många hela svängningar motsvarar ett stygn? Hur stor är amplituden om vändlägena ligger 8,4 mm från varandra?', 'Hur många svängningar gör bladet varje sekund? Hur stor är amplituden om vändlägena ligger 20 mm från varandra?')], {'rättSvar': 1.8849555921538759, 'tolerans': 0.0283}),
    ('fy2', '3.346'): (r'1{,}3\cdot10^{-10}', [
        (r'massan \(1{,}3\cdot10^{-10}\)', r'massan \(1{,}5\cdot10^{-10}\)'), (r'\(-1{,}5\cdot10^{-13}\)', r'\(-2{,}0\cdot10^{-13}\)'), ('farten 18 m/s', 'farten 20 m/s'), ('1,6 cm', '2,0 cm'), (r'styrkan \(1{,}4\cdot10^6\)', r'styrkan \(1{,}0\cdot10^6\)'), ('>18 m/s<', '>20 m/s<'),
        (r'\frac{0{,}016}{18}\approx8{,}89\cdot10^{-4}', r'\frac{0{,}020}{20}=1{,}0\cdot10^{-3}'), (r'1{,}5\cdot10^{-13}\cdot1{,}4\cdot10^6=2{,}100\cdot10^{-7}', r'2{,}0\cdot10^{-13}\cdot1{,}0\cdot10^6=2{,}000\cdot10^{-7}'), (r'1{,}3\cdot10^{-10}\cdot9{,}82\approx0{,}0128\cdot10^{-7}', r'1{,}5\cdot10^{-10}\cdot9{,}82\approx0{,}0147\cdot10^{-7}'),
        (r'(2{,}100-0{,}0128)\cdot10^{-7}\approx2{,}0872', r'(2{,}000-0{,}0147)\cdot10^{-7}\approx1{,}9853'), (r'\frac{2{,}0872\cdot10^{-7}}{1{,}3\cdot10^{-10}}\approx1606', r'\frac{1{,}9853\cdot10^{-7}}{1{,}5\cdot10^{-10}}\approx1324'),
        (r'\frac{1606\cdot(8{,}89\cdot10^{-4})^2}{2}\approx6{,}3', r'\frac{1324\cdot(1{,}0\cdot10^{-3})^2}{2}\approx6{,}6'), ('6,3·10⁻⁴ m', '6,6·10⁻⁴ m'), (r'1606\cdot8{,}89\cdot10^{-4}\approx1{,}43', r'1324\cdot1{,}0\cdot10^{-3}\approx1{,}32'), (r'\frac{1{,}43}{18}\approx0{,}0794', r'\frac{1{,}32}{20}\approx0{,}066'),
        (r'\alpha\approx4{,}5^\circ', r'\alpha\approx3{,}8^\circ'), ('4,5°', '3,8°')], {'rättSvar': [0.0006617566666666667, 3.7860661749041515]}),
    ('mato1', '1.435'): ('antalet människor på jorden', [
        ('Enligt en modell kan antalet människor på jorden, i miljarder, beskrivas med', 'Rådjur har kommit till en ö. Enligt en modell är antalet rådjur på ön'), (r'\frac{11}{1+3{,}4\cdot 0{,}97^{t}}', r'\frac{800}{1+4{,}2\cdot 0{,}85^{t}}'), ('antalet år efter 1950', 'antalet år efter 2015'), ('närmar sig antalet människor', 'närmar sig antalet rådjur'),
        (r'0{,}97^{t}\to0', r'0{,}85^{t}\to0'), (r'3{,}4\cdot 0{,}97^{t}', r'4{,}2\cdot 0{,}85^{t}'), (r'\frac{11}{1+0}=11', r'\frac{800}{1+0}=800'), ('Befolkningen planar ut', 'Antalet planar ut'), ('Modellen säger att jordens befolkning planar ut mot 11 miljarder.', 'Modellen säger att antalet rådjur planar ut mot 800.'), ('11 miljarder', '800 rådjur'), ('0{,}97^t', '0{,}85^t')], {'rättSvar': 800, 'svarEnhet': 'rådjur'}),
    ('mato1', '4.248'): ('120 m från varandra', [
        ('120 m från varandra', '95 m från varandra'), (r'\(48^\circ\)', r'\(55^\circ\)'), (r'\(67^\circ\)', r'\(62^\circ\)'), (r'180^\circ-48^\circ-67^\circ=65', r'180^\circ-55^\circ-62^\circ=63'), (r'\frac{AT}{\sin67^\circ}=\frac{120}{\sin65^\circ}', r'\frac{AT}{\sin62^\circ}=\frac{95}{\sin63^\circ}'),
        (r'\frac{120\cdot\sin67^\circ}{\sin65^\circ}\approx121{,}9', r'\frac{95\cdot\sin62^\circ}{\sin63^\circ}\approx94{,}14'), (r'\sin48^\circ=\frac{h}{AT}', r'\sin55^\circ=\frac{h}{AT}'), (r'121{,}9\cdot\sin48^\circ\approx90{,}6', r'94{,}14\cdot\sin55^\circ\approx77{,}1'), ('90,6 m', '77,1 m'),
        ('>120 m<', '>95 m<'), ('x2="204.5" y2="42.0"', 'x2="180.0" y2="29.4"'), ('<text x="204.5" y="33.0"', '<text x="180.0" y="21.0"'), ('<circle cx="204.5" cy="42.0"', '<circle cx="180.0" cy="29.4"'), ('A 24 24 0 0 0 71.1 190.2', 'A 24 24 0 0 0 68.8 188.3'), ('M 266.4 187.7 A 22 22', 'M 264.7 188.6 A 22 22'), ('>48°<', '>55°<'), ('>67°<', '>62°<')], {}),
    ('mato1', '4.23'): ('18 km österut', [
        ('Ett fartyg seglar 18 km österut och därefter 25 km i en riktning som ligger 60° norr om öst. Hur långt är fartyget', 'En segelbåt seglar 14 km österut och därefter 22 km i en riktning som ligger 50° norr om öst. Hur långt är segelbåten'),
        ('Fartyget seglar 18 kilometer österut, sedan 25 kilometer 60 grader', 'Segelbåten seglar 14 kilometer österut, sedan 22 kilometer 50 grader'), ('där fartyget byter', 'där segelbåten byter'), (r'180^\circ-60^\circ=120^\circ', r'180^\circ-50^\circ=130^\circ'), ('Kursändringen 60°', 'Kursändringen 50°'), ('vinkeln 120°', 'vinkeln 130°'),
        (r'18^2+25^2-2\cdot18\cdot25\cos120^\circ', r'14^2+22^2-2\cdot14\cdot22\cos130^\circ'), ('=324+625+450=1399', r'\approx196+484+396=1076'), ('ur 1399', 'ur 1076'), (r'\sqrt{1399}\approx37{,}4', r'\sqrt{1076}\approx32{,}8'), ('37,4 km', '32,8 km'),
        ('>18 km<', '>14 km<'), ('>25 km<', '>22 km<'), ('>60°<', '>50°<'), ('x2="276.75" y2="35.62"', 'x2="319.36" y2="35.49"'), ('A30 30 0 0 0 198 172.02', 'A30 30 0 0 0 202.3 175'), ('<text x="246.5" y="110.3"', '<text x="262" y="120"'), ('<text x="215" y="176"', '<text x="218" y="181"'), ('<text x="282" y="36"', '<text x="325" y="36"')], {'rättSvar': 32.8}),
    ('mato1', '4.73'): ('80 m från varandra', [
        ('80 m från varandra', '120 m från varandra'), (r'är 51° vid', r'är 44° vid'), ('och 68° vid', 'och 58° vid'), (r'180^\circ-51^\circ-68^\circ=61', r'180^\circ-44^\circ-58^\circ=78'), ('mittemot 68°', 'mittemot 58°'), (r'80\cdot\frac{\sin68^\circ}{\sin61^\circ}\approx84{,}8', r'120\cdot\frac{\sin58^\circ}{\sin78^\circ}\approx104{,}04'),
        (r'AP\cdot\sin51^\circ\approx84{,}8\cdot0{,}777\approx65{,}9', r'AP\cdot\sin44^\circ\approx104{,}04\cdot0{,}6947\approx72{,}3'), ('65,9 m', '72,3 m')], {'rättSvar': 72.3}),
    ('mato1', '3.1045'): ('stolar', [('stolar är', 'lampor är'), ('Vid 40 stolar', 'Vid 40 lampor'), (r'0{,}5x^2+10x+2000', r'0{,}2x^2+30x+1500'), ("K'(x)=x+10", "K'(x)=0{,}4x+30"), ("K'(40)=50", "K'(40)=46"), ('En stol till kostar cirka 50 kr', 'En lampa till kostar cirka 46 kr'), ('50 kr per stol', '46 kr per lampa'), ('en stol till', 'en lampa till')], {'rättSvar': 46}),
    ('mato1', '4.83'): ('42 m, 55 m och 63 m', [
        ('42 m, 55 m och 63 m', '38 m, 47 m och 59 m'), ('42 m och 55 m', '38 m och 47 m'), (r'\frac{42^2+55^2-63^2}{2\cdot42\cdot55}\approx0{,}1775', r'\frac{38^2+47^2-59^2}{2\cdot38\cdot47}\approx0{,}0482'), (r'C\approx79{,}8', r'C\approx87{,}2'), (r'\frac{42\cdot55\cdot\sin79{,}8^\circ}{2}\approx1137', r'\frac{38\cdot47\cdot\sin87{,}2^\circ}{2}\approx892'), ('1140 m²', '892 m²')], {}),
    ('mato1', '4.678'): (r'20-16\cos v', [(r'20-16\cos v', r'25-22\cos v'), (r'-16\cos v', r'-22\cos v'), (r'20-16\cdot(-1)=36', r'25-22\cdot(-1)=47')], {}),
    ('matf1', '4.557'): ('har 200 bakterier', [
        ('har 200 bakterier, och 8,0 timmar senare har den 500', 'har 160 bakterier, och 6,0 timmar senare har den 240'), ('på åtta timmar', 'på sex timmar'), (r'\frac{500}{200}=2{,}5', r'\frac{240}{160}=1{,}5'), ('under tre perioder', 'under fyra perioder'), ('24/8=3', '24/6=4'), (r'200\cdot2{,}5^3=3125', r'160\cdot1{,}5^4=810'),
        ('Efter 8, 16 och 24 timmar ger modellen 500, 1 250 respektive 3 125 bakterier', 'Efter 6, 12, 18 och 24 timmar ger modellen 240, 360, 540 respektive 810 bakterier'), ('3 125 bakterier', '810 bakterier'), ('åttatimmarsperioder', 'sextimmarsperioder')], {'rättSvar': 810}),
}

# fel tidsenhet i facit (tiden är given i timmar) och svarsrad med två värden
RATTA = {('mato1', '3.952'): [(r'\text{C/min}', r'\text{C/h}')], ('mato1', '2.763'): [(r'\text{C/min}', r'\text{C/h}')],
         ('mato1', '4.489'): [(r'\(70{,}8\approx71\) s', 'Cirka 71 s')]}


def main():
    skriv = '--skriv' in sys.argv
    for bank in ('fy1', 'fy2', 'ma1', 'mato1', 'matf1'):
        k = Kortbyte(bank)
        n = 0
        for (b, i), (marke, par, falt) in B.items():
            if b != bank:
                continue
            q = k.kopia(i)
            synlig = q['t'].replace('\u00a0', ' ')
            if marke not in synlig:
                continue
            anv = set()
            regel = re.compile('|'.join(re.escape(a).replace(r'\ ', '[ \u00a0]') for a, _ in sorted(par, key=lambda p: -len(p[0]))))
            slag = dict(par)

            def byt(m):
                a = m[0].replace('\u00a0', ' ')
                anv.add(a)
                return slag[a]
            for f, v in list(q.items()):
                if f not in ('id', 'omr', 'kurs', 'familj', 'familjNyckel', 'typ', 'niva'):
                    q[f] = ga(v, lambda s: regel.sub(byt, s))
            for a in slag:
                if a not in anv:
                    print('  oanvänd', bank, i, a[:70])
            for f, v in falt.items():
                assert f in q, (i, f)
                q[f] = v
            for d in q.get('spelDelar') or []:
                assert 'rättSvar' not in d or d['rättSvar'] is None or not falt, i
            k.byt(q)
            n += 1
        for (b, i), par in RATTA.items():
            if b != bank:
                continue
            q = k.kopia(i)
            for a, ny in par:
                q = ga(q, lambda s: s.replace(a, ny))
            if q != k.Q[i]:
                k.byt(q)
                n += 1
            assert all(ny in json.dumps(q, ensure_ascii=False).replace('\\\\', '\\').replace('\u00a0', ' ') for _, ny in par), i
        if bank == 'matf1':  # P(7,5) är två tal, inte ett decimaltal
            for i in list(k.Q):
                if k.Q[i].get('omr') != 'permutationer':
                    continue
                q = k.kopia(i)
                q = ga(q, lambda s: re.sub(r'\bP\((\d+)\{,\}(\d+)\)', r'P(\1,\\,\2)', s))
                if q != k.Q[i]:
                    k.byt(q)
                    n += 1
        if bank == 'ma1':
            q = ga(k.kopia('0.1074'), lambda s: s.replace('Exakt med samma antaganden blir det cirka', 'Utan avrundningar på vägen blir det cirka'))
            if q != k.Q['0.1074']:
                k.byt(q)
                n += 1
        print(bank, n)
        k.spara(skriv)


if __name__ == '__main__':
    main()
