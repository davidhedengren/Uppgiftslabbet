# Ma3c kontinuitet, fas 5 (2026-12-16): ledtråden i 1.1616 följer det nya sammanhanget (motorcykel i stället för bil).
# Uppgiftstexterna skrivs om med tools/sprak/apply.py mato1 tools/sprak/omskr/mato1_topp_kontinuitet.py --skriv.
# Kan köras om.
import io, json, os

FIL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uppgiftermato1.js')
FORE = json.dumps('<p>Hur långt har bilen kört efter 3 sekunder enligt det första uttrycket?</p>', ensure_ascii=False)
EFTER = json.dumps('<p>Hur långt har motorcykeln kört efter 3 sekunder enligt det första uttrycket?</p>', ensure_ascii=False)

t = io.open(FIL, encoding='utf-8', newline='').read()
if t.count(EFTER) == 1:
    print('redan gjort')
else:
    assert t.count(FORE) == 1, t.count(FORE)
    t = t.replace(FORE, EFTER)
    io.open(FIL, 'w', encoding='utf-8', newline='').write(t)
    print('1.1616: ledtråden ändrad')
