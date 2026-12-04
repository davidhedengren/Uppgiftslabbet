GRUPPER = [
 ("Indirekt fråga efter uppmaning", [
  r"Bestäm hur\b", r"Bestäm vilk", r"Bestäm vid vilk", r"Beräkna hur\b", r"Undersök om\b", r"Undersök vilk|Undersök åt",
  r"Avgör om\b", r"Ange vilk", r"(?:^|[.?!] )Hur många [^.?!]*\?", r"(?:^|[.?!] )Hur stor[^.?!]*\?", r"(?:^|[.?!] )Vilken [^.?!]*\?"]),
 ("Hänvisning till figur, graf, modell", [
  r"Se figur", r"enligt figuren", r"i figuren nedan|I figuren nedan", r"Använd (?:figuren|grafen|modellen|diagrammet|tabellen)",
  r"enligt modellen", r"med hjälp av grafen|Med hjälp av grafen", r"Figuren visar grafen", r"Figuren visar graferna",
  r"Grafen visar", r"Tabellen visar", r"I tabellen", r"I diagrammet", r"visas\b", r"är ritad|är ritade|har ritats"]),
 ("Beteckningar och variabler", [
  r"\bLåt\b", r"\bdär [a-zA-Z]\b", r"\bdär [A-ZÅÄÖ]\b", r"är en funktion av", r"betecknas\b", r"\bkallas\b",
  r"som funktion av", r"beskrivs av|beskrivas med|beskrivs med", r"\bges av\b", r"\bgäller\b", r"anger\b"]),
 ("Personer och handling", [
  r"\bman\b", r"\bdu\b", r"\bDu\b", r"\bvi\b", r"\bhon\b|\bhan\b|\bHon\b|\bHan\b", r"\bsin\b|\bsitt\b|\bsina\b",
  r"\bett företag\b|\bEtt företag\b", r"\bfår i uppgift\b", r"\bkommer fram till\b", r"\bfunderar\b"]),
 ("Bankens egna vanor", [
  r"\balltså\b", r"\bungefär\b", r"\bexakt\b", r"Bortse från", r"\bverklig", r"\bvarje\b", r"\bsamma\b", r"\bandra\b",
  r"\bden här\b|\bdet här\b|\bdessa\b|\bdenna\b", r"\bnu\b", r"\bdärefter\b|\bsedan\b", r"\bfortfarande\b", r"\bbåda\b",
  r"\bi stället\b", r"\bfrån början\b", r"\bfrån stillastående\b", r"\bstår stilla\b", r"\bfrån vila\b|\bvila\b",
  r"\bförenklad modell\b|\benkel modell\b", r"\bkonstant\b"]),
]
