# Fysik 2 · hjälpmedel och granskning den 17 december 2026

Alla 1 928 uppgifter har nu ett uttryckligt val för båda hjälpmedlen. Tidigare saknade 623 uppgifter båda fälten och 37 bara GeoGebra. I Uppgiftslabbet räknades ett saknat värde som nej i filtret. Kunskapsgymmet tillät redan miniräknare för hela fysikkursen.

**Omfattning.** Genomgången gäller hjälpmedlen i 660 huvuduppgifter i 34 områden och deras 308 delkort, två tidigare nekade digitala lösningar samt en upprepning i spoleuppgifterna. Det är ingen fullständig omräkning av hela banken. [Verktygsreglerna](PEDAGOGISKA_REGLER.md#verktygsval-i-varje-granskning) ger alla fysikelever tillgång till miniräknare. Övriga val följer det eleven behöver göra.

## Åtgärdade uppgifter och återkoppling

| Uppgift | Beslut | Förslag på kommentar |
|---|---|---|
| Alla id:n i tabellen nedan | Fyll i saknade fält miniräknare och geogebra. | Miniräknare är tillåten i fysik. Det syns nu även när du filtrerar uppgifter i Uppgiftslabbet. |
| 2.170 | GeoGebra tillåtet | Vid första minimum är vägskillnaden en halv våglängd. Lös ekvationen för skillnaden mellan de två avstånden. Det ger cirka 1,00 m. |
| 2.171 a och b | Huvuduppgiften och b tillåter GeoGebra. I a räcker miniräknare. Båda fälten anges även i respektive delkort. | I a ger dubbla vägskillnaden vid P våglängden 0,864 m och därmed frekvensen 394 Hz. I b får du använda GeoGebra för att hitta nästa maximum, cirka 1,33 m från M. |
| 2.356 | geogebra ändrat från nej till ja | Mikrofonen ska flyttas tills vägskillnaden är 340/(2 · 474) meter. Lösningen med de båda rotuttrycken ger 0,425 m. |
| 4.404 | geogebra ändrat från nej till ja | Brytningsvinkeln är 10° mindre än infallsvinkeln. Med vinklar i grader ger sin i = 1,33 sin(i − 10°) infallsvinkeln 36,7°. |
| 3.585 | Pedagogisk variation i t, ledtrad, s och rättSvar. Tidigare samma tredubbling från 30 Ω till 90 Ω som 3.546. | Nu sänks frekvensen från 80 till 40 Hz. Eftersom spolen är densamma halveras reaktansen från 30 till 15 Ω. |

I 2.170 och 2.171b är det läget som är obekant i två rotuttryck. Det motiverar samma verktyg som i 2.625. Även 2.356 och 4.404 har uttryckligen en numerisk eller grafisk metod i facit. De befintliga svaren stämmer. Ingen annan uppgift än 3.585 har fått ändrade svarsdata. I den uppgiften är nivå 1, E och exakt heltal i Ω kvar. Ingen ny figur behövs för en frekvenskvot. Id:n, urval, poäng, toleranser, figurer och kursstrukturer är oförändrade. De 44 uppgifter som var pausade är fortsatt pausade.

## Granskad – inget fel

- 2.625 tillåter redan GeoGebra för nästa maximum. Samma vägskillnadsmetod ger ungefär 0,82 m.
- 3.546 har fortsatt 90 Ω eftersom 150/50 = 3. Närliggande 3.140, 3.141, 3.544, 3.547 och 3.641 prövar direkt insättning, ström, induktans eller diagramavläsning. Miniräknare räcker.
- 1.126 anger även en andragradsekvation som kan lösas direkt. I 1.40, 1.42 och 1.71 kan eleven arbeta med andragradsekvationer i tangens för kastvinkeln. I 2.6, 2.18, 3.90 och 5.47 läser eleven av färdiga diagram. I 2.126–2.130 och 2.144–2.147 skissar eleven noder och bukar. I 4.60 ger två mätningar två ekvationer. Ingen av dessa metoder kräver ett digitalt grafverktyg.
- 2.149, 2.150, 2.167–2.169 och 2.171a utgår från en känd position. Avstånden kan beräknas direkt. 4.10 har en given infallsvinkel. 5.53a–c kräver logaritmer och potenser som miniräknaren klarar.
- De åtta tilläggen 6.358–6.365 fungerar i de befintliga beräkningstesterna. Det äldre facittestet räknade bara de 37 ursprungliga uppgifterna. Nu kontrolleras även de åtta nya id:na samt de tidigare tolv delfaciten. I Kunskapsgymmet synkades också tidsdilatationstestet med master efter tillägget 6.366–6.373.

## Kontroller och kvarstående fynd

- `node --test tools/fy2-*.test.js tools/kvalitetslyft-fas4-fy2-*.test.js` gav 76 av 76. Före granskningen gav samma urval 70 av 72. De två felen gällde 3.585 och antalet energikort. Fy2- och LC-testerna i `tools/mangdtraning*.test.js` gav 15 av 15. Kunskapsgymmets `tools/fy2-*.test.js` gav 13 av 13.
- Lokal Chromium vid 390 och 1 366 pixlar. Uppgiftslabbets filter gav 1 928 med miniräknare, noll utan och fem med GeoGebra. Ikonerna på de fem korten granskades på en separat lokal visningsyta. I Kunskapsgymmet kontrollerades 2 465 unika spelbara kort efter uppdelning och arv. Samtliga hade räknarknapp. Bara 2.170, 2.171b, 2.356, 2.625 och 4.404 visade GeoGebra. Inga fynd med kvFacit. Alla 32 [svarsförsök](../tools/fy2-hjalpmedel-2026-12-17.varianter.json) prövades på båda bredderna med förväntat utfall. Inga elevkonton användes.
- [Nya tester](../tools/fy2-hjalpmedel-2026-12-17.test.js) omfattar även oberoende numerisk kontroll. För att köra svaren med KG och DEPS enligt skriptet används `node tools/kg-sjalvrattning-kontroll.cjs fy2 uppgifter2.js tools/fy2-hjalpmedel-2026-12-17.varianter.json 2.170 2.171 2.356 2.625 4.404 3.546 3.585`.
- Validatorn gav 0 ERROR, 0 WARNING och 51 INFO i Fy2. Alla åtta banker tillsammans gav 0 ERROR, 111 WARNING och 1 427 INFO på 28 391 uppgifter. De fyra fynden om alternativ i 3.587, 3.600, 5.51 och 5.489 är sedan tidigare [avgränsade](KVALITETSLYFT_FAS4_FY2_2026-12-16.md).
- **Kvar att utreda utanför Fy2.** Det gemensamma testet `tools/verktygspolicy-2026-10-14.test.js` gav tre av fyra. Ma2 4.44 och 4.115 har senare fått lösningar med GeoGebra, men oktobertestet förväntar sig fortfarande nej. Se [4.44](MA2_NORMALFORDELNING_MITTEN_2026-11-05.md) och [4.115](MA2_NORMALFORDELNING_GRUND_2026-11-05.md). Ma2 och den gemensamma testfilen lämnades orörda. Inga rapporter har besvarats eller avslutats.

## De 660 uppgifterna med saknade hjälpmedelsfält

Delbokstäverna avser alla kontrollerade delkort. Ett delkort ärver huvuduppgiftens verktyg om det saknar ett eget värde. Bara 2.171 behöver olika behörigheter mellan delarna.

| Område | Antal huvuduppgifter | Uppgifter och delkort |
|---|---:|---|
| cirkel | 27 | 1.1a–b, 1.5a–b, 1.7a–b, 1.8a–c, 1.9, 1.10a–b, 1.11, 1.12a–b, 1.13, 1.14a–b, 1.15a–b, 1.31a–c, 1.32a–c, 1.33a–c, 1.34a–c, 1.35a–c, 1.36a–d, 2.43, 1.80a–b, 1.81, 1.82, 1.83, 1.85, 1.86, 1.87, 1.88, 2.177 |
| kast | 41 | 1.16a–b, 1.17a–b, 1.18, 1.19a–b, 1.20a–b, 1.21, 1.22a–b, 1.23a–c, 1.24, 1.25a–b, 1.26, 1.27, 1.28, 1.29a–b, 1.30a–c, 1.37a–c, 1.38a–c, 1.40a–c, 1.41a–c, 1.42a–c, 1.58a–c, 1.59a–b, 1.60a–b, 1.61a–c, 1.62a–c, 1.63a–c, 1.64a–c, 1.65a–c, 1.66a–c, 1.67a–c, 1.68a–c, 1.69a–c, 1.70a–b, 1.71a–c, 1.72a–c, 1.73a–c, 1.74a–b, 1.75a–d, 1.76a–c, 1.77a–c, 1.78a–b |
| fjadrar | 22 | 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 2.10, 2.11, 2.12, 2.13, 2.14, 2.15, 2.174a–b, 2.180, 2.181, 2.182, 2.183, 2.184, 2.185 |
| svangningar | 15 | 2.16, 2.17, 2.18, 2.19, 2.20, 2.21, 2.22, 2.23, 2.24, 2.25, 2.26, 2.27, 2.28, 2.29, 2.30 |
| pendlar | 15 | 2.31, 2.32, 2.33, 2.34, 2.35, 2.36, 2.37, 2.38, 2.39, 2.40, 2.41, 2.42, 2.44, 2.45, 2.176 |
| vagrorelser | 24 | 2.46, 2.47, 2.48, 2.49, 2.50, 2.51, 2.53, 2.54a–b, 2.55, 2.56, 2.57, 2.58, 2.60, 2.61, 2.62, 2.63, 2.64, 2.66, 2.68, 2.119, 2.120, 2.186, 2.187, 2.188 |
| staende_vagor | 22 | 2.52, 2.59, 2.65, 2.67, 2.70, 2.123, 2.125, 2.131, 2.132, 2.134, 2.136, 2.137, 2.138, 2.139, 2.144, 2.145, 2.147, 2.178a–c, 2.189, 2.190, 2.191, 2.192 |
| ljud_horsel | 24 | 2.71, 2.72, 2.83, 2.96, 2.97, 2.98, 2.100, 2.102, 2.106, 2.107, 2.108, 2.109, 2.110, 2.111, 2.112, 2.113, 2.114, 2.115, 2.194, 2.195, 2.196, 2.197, 2.173a–c, 2.301 |
| ljudvagor | 30 | 2.73, 2.74, 2.75, 2.76, 2.77, 2.79, 2.80, 2.81, 2.82, 2.84, 2.86, 2.87, 2.88, 2.89, 2.91, 2.92, 2.93, 2.94, 2.126, 2.127, 2.128, 2.129, 2.130, 2.133a–b, 2.140, 2.141, 2.142, 2.143, 2.146, 2.193 |
| interferens | 24 | 2.78, 2.85, 2.95, 2.122, 2.124, 2.148, 2.149, 2.150, 2.153a–b, 2.154a–b, 2.155, 2.157a–b, 2.158, 2.159, 2.160a–c, 2.161, 2.162a–b, 2.163, 2.167, 2.168, 2.169, 2.170, 2.171a–b, 2.175 |
| elektriska_falt | 15 | 3.1, 3.2a–b, 3.3a–b, 3.4, 3.5a–b, 3.6a–c, 3.25, 3.72, 3.73, 3.81, 3.83, 3.84, 3.104a–c, 3.105, 3.111a–b |
| magnetism | 15 | 3.7, 3.8, 3.27, 3.36, 3.37, 3.40, 3.41, 3.44, 3.57, 3.58, 3.59, 3.60, 3.67, 3.69, 3.71 |
| orsted | 29 | 3.9, 3.33, 3.39, 3.43, 3.64, 3.65, 3.66, 3.100, 3.101, 3.123, 3.124, 3.125, 3.126, 3.145, 3.146, 3.147, 3.148, 3.149, 3.150, 3.151, 3.152, 3.153, 3.154, 3.155, 3.156, 3.157, 3.158, 3.159, 3.160 |
| laddade_partiklar | 51 | 3.10, 3.11a–b, 3.12, 3.28, 3.45, 3.46, 3.47, 3.48a–b, 3.49, 3.50, 3.51, 3.52, 3.53, 3.54, 3.55, 3.56, 3.61, 3.62, 3.68, 4.16, 4.32a–b, 4.33, 4.34, 4.35a–b, 4.37a–b, 4.38a–b, 4.39a–b, 4.40a–b, 4.41, 4.43a–b, 4.44, 4.45, 4.46a–c, 4.47a–b, 4.48a–c, 4.50a–c, 4.57, 3.113, 3.114a–c, 3.173, 3.174, 3.175, 3.176, 3.177, 3.178, 3.179, 3.180, 3.181, 3.182, 3.183, 3.184 |
| jordens_magnetfalt | 8 | 3.13, 3.14, 3.15, 3.29, 3.35, 3.38, 3.110, 3.229 |
| induktion | 28 | 3.16, 3.30, 3.75, 3.76, 3.86, 3.87, 3.90, 3.92, 3.93, 3.94, 3.95, 3.96, 3.97, 3.98, 3.103a–b, 3.130, 3.131, 3.132, 3.193, 3.194, 3.195, 3.196, 3.203, 3.204, 3.205, 3.206, 3.207, 3.208 |
| induktion_ledare | 6 | 3.17a–b, 3.18a–c, 3.88, 3.91, 3.133, 3.134 |
| vaxelstrom | 16 | 3.19, 3.20a–b, 3.21a–d, 3.31, 3.32, 3.77, 3.78, 3.79, 3.89, 3.106, 3.135, 3.136, 3.137, 3.138, 3.139, 3.107 |
| vaxelstrom_spole_kondensator | 12 | 3.22, 3.23a–b, 3.24a–c, 3.108, 3.109, 3.112a–b, 3.140, 3.141, 3.142, 3.143, 3.144, 3.303 |
| kast_elfalt | 8 | 3.26, 3.74, 3.80, 3.82, 3.85, 4.17a–b, 4.31a–c, 4.49a–d |
| spolar | 39 | 3.34, 3.42, 3.63, 3.70, 3.99, 3.102, 3.127, 3.128, 3.129, 3.185, 3.186, 3.187, 3.188, 3.189, 3.190, 3.191, 3.192, 3.209, 3.210, 3.211, 3.212, 3.213, 3.214, 3.215, 3.216, 3.217, 3.218, 3.219, 3.220, 3.221, 3.222, 3.223, 3.224, 3.225, 3.226, 3.227, 3.228, 3.301, 3.302 |
| em_vagor | 16 | 4.1, 4.2a–b, 4.3, 4.22, 4.53, 4.61, 4.62, 4.63, 4.314, 4.315, 4.316, 4.334, 4.335, 4.336, 4.337, 4.338 |
| vagrorelselara | 17 | 4.4, 4.5a–b, 4.6, 4.23, 4.56a–b, 4.64, 4.65, 4.66, 4.67, 4.318, 4.319, 4.320, 4.329, 4.330, 4.331, 4.332, 4.333 |
| temperaturstralning | 17 | 4.7, 4.8, 4.9, 4.24, 4.54, 4.59a–c, 4.68, 4.69, 4.70, 4.71, 4.321, 4.322, 4.349, 4.350, 4.351, 4.352, 4.353 |
| straloptik | 16 | 4.10, 4.11a–b, 4.12, 4.25, 4.55, 4.301, 4.302, 4.303, 4.304, 4.306, 4.307, 4.344, 4.345, 4.346, 4.347, 4.348 |
| ljus_partikelstrom | 18 | 4.13, 4.14a–b, 4.15a–b, 4.26, 4.29, 4.30, 4.51a–c, 4.60a–c, 4.72, 4.73, 4.74, 4.75, 4.323, 4.339, 4.340, 4.341, 4.342, 4.343 |
| de_broglie | 4 | 4.18a–c, 4.27, 4.36a–b, 4.42a–c |
| atomstruktur | 17 | 4.19, 4.20a–b, 4.21, 4.28, 4.52, 4.58a–b, 4.308, 4.309, 4.310, 4.311, 4.312, 4.313, 4.324, 4.325, 4.326, 4.327, 4.328 |
| farg_ljusstyrka | 11 | 5.1, 5.2a–b, 5.3, 5.9, 5.38a–e, 5.46, 5.47a–b, 5.54a–c, 5.311, 5.312, 5.313 |
| exoplaneter | 17 | 5.4, 5.5, 5.6, 5.44a–b, 5.50a–b, 5.55, 5.56, 5.57, 5.64, 5.320, 5.321, 5.322, 5.327, 5.328, 5.329, 5.330, 5.331 |
| stjarnornas_utveckling | 6 | 5.7, 5.8, 5.49a–b, 5.309, 5.310, 5.315 |
| kosmologi | 29 | 5.10, 5.11a–b, 5.12, 5.13, 5.14, 5.15, 5.45, 5.51, 5.52a–c, 5.58, 5.59, 5.60, 5.301, 5.302, 5.303, 5.304, 5.305, 5.306, 5.307, 5.308, 5.316, 5.317, 5.318, 5.319, 5.332, 5.333, 5.334, 5.335, 5.336 |
| avstandsmatning | 9 | 5.16a–c, 5.17, 5.18, 5.19a–b, 5.20a–b, 5.21, 5.22, 5.23, 5.53a–c |
| magnituder | 12 | 5.25a–b, 5.26, 5.27a–b, 5.28, 5.29, 5.36, 5.37a–b, 5.40a–d, 5.43, 5.61, 5.62, 5.63 |
