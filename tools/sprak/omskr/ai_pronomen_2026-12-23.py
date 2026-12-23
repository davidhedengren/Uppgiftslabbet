# Pronomen som gissas från ett namn byts mot namnet (språkgranskning 2026-12-23). Körs med tools/sprak/ai_byt.py.
R = {
    '2.82': [('Hon gör en läxa. Sedan får hon M (matte) med 2 dagar kvar. Därefter gör hon två läxor till.',
              'Först gör Lisa en läxa. Sedan tillkommer läxan M (matte) med 2 dagar kvar, och därefter gör Lisa två läxor till.'),
             ('Vilken läxa är kvar när hon har gjort tre läxor?', 'Vilken läxa är kvar när Lisa har gjort tre läxor?')],
}
# Notationen f(n), inte f (2.72).
R['2.72'] = [('om alla noder har olika f-värden?', 'om alla noder har olika f(n)-värden?')]
