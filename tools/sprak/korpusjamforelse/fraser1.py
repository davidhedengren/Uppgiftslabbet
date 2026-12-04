GRUPPER = [
 ("Frågeverb i början av mening", [
  r"(?:^|[.?!] )Bestäm\b", r"(?:^|[.?!] )Beräkna\b", r"(?:^|[.?!] )Lös ekvationen", r"(?:^|[.?!] )Ange\b",
  r"(?:^|[.?!] )Förenkla\b", r"(?:^|[.?!] )Visa att\b", r"(?:^|[.?!] )Undersök\b", r"(?:^|[.?!] )Teckna\b",
  r"(?:^|[.?!] )Skriv\b", r"(?:^|[.?!] )Ge ett exempel", r"(?:^|[.?!] )Förklara\b", r"(?:^|[.?!] )Avgör\b",
  r"(?:^|[.?!] )Hur stor\b", r"(?:^|[.?!] )Hur många\b", r"(?:^|[.?!] )Hur lång\b", r"(?:^|[.?!] )Vilken\b",
  r"(?:^|[.?!] )Vilket\b", r"(?:^|[.?!] )Vilka\b", r"(?:^|[.?!] )Vad\b", r"(?:^|[.?!] )Rita\b",
  r"(?:^|[.?!] )Uppskatta\b", r"(?:^|[.?!] )Jämför\b", r"(?:^|[.?!] )Derivera\b", r"(?:^|[.?!] )Faktorisera\b",
  r"(?:^|[.?!] )Utveckla\b", r"(?:^|[.?!] )Para ihop\b", r"(?:^|[.?!] )Markera\b", r"(?:^|[.?!] )Kan\b",
  r"(?:^|[.?!] )Är\b", r"(?:^|[.?!] )Har\b", r"(?:^|[.?!] )Stämmer\b"]),
 ("Motivering och redovisning", [
  r"Motivera ditt svar", r"Motivera\.", r"Motivera\b", r"Endast svar krävs", r"Redovisa", r"Förklara hur du",
  r"Förklara varför", r"Visa hur du", r"Visa din", r"med hjälp av (?:grafen|figuren|diagrammet|tabellen)",
  r"utan räknare", r"utan att", r"algebraiskt", r"exakt värde", r"Svara exakt", r"exakt"]),
 ("Funktioner och figurer", [
  r"Funktionen f ges av", r"För funktionen f gäller", r"Figuren visar", r"I figuren", r"Grafen visar",
  r"I koordinatsystemet", r"Diagrammet visar", r"Tabellen visar", r"I tabellen", r"grafen till",
  r"Grafen till funktionen", r"se figur", r"enligt figuren", r"Figuren nedan", r"nedan"]),
 ("Sammanhang och personer", [
  r"\bEn elev\b", r"\beleven\b", r"\bDu\b", r"\bdu\b", r"\bman\b", r"\bvi\b", r"\bAnna\b|\bErik\b|\bLisa\b|\bOlle\b",
  r"\bsäger\b", r"\bpåstår\b", r"\bhävdar\b", r"\bmenar\b", r"\btycker\b", r"\bvill\b", r"\bska\b", r"\bkommer att\b"]),
 ("Villkor och förbehåll", [
  r"\bAntag att\b", r"\bAnta att\b", r"\bAnta\b", r"\bBortse från\b", r"\bförutsätt\b", r"\bgäller att\b",
  r"\bdär\b", r"\boch där\b", r"\bså att\b", r"\bsamt\b", r"\bdvs\b|\bdet vill säga\b", r"\balltså\b",
  r"\brespektive\b", r"\bunder förutsättning\b", r"\bgivet\b|\bGivet\b", r"\bkänd\b", r"\bokänd\b"]),
 ("Ord som kan låta konstruerade", [
  r"\bmodell\w*", r"\bsituation\w*", r"\bsammanhang\w*", r"\bscenario\w*", r"\bkontext\w*", r"\bsystematisk\w*",
  r"\bkorrekt\w*", r"\briktig\w*", r"\brimlig\w*", r"\bobjekt\b", r"\bstorhet\w*", r"\bparameter\w*",
  r"\bfaktisk\w*", r"\bverklig\w*", r"\bsammanlagt\b", r"\btotalt\b", r"\btillsammans\b", r"\bresulterande\b",
  r"\bbeskriv\w*", r"\bTolka\b|\btolka\b", r"\bnoggrann\w*", r"\bapproximativ\w*|\bungefär\b|\bcirka\b",
  r"\bminst\b", r"\bhögst\b", r"\bbåda\b", r"\bvarje\b", r"\bgenomsnitt\w*", r"\bmedel\w*"]),
]
