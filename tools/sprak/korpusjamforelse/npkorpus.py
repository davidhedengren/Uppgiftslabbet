"""Text ur frisläppta nationella prov och kursprov i OneDrive (bara elevversionen, inga lösningar)."""
import os, re, json, sys
import pymupdf, docx
ROT = r"C:\Users\Hedav\OneDrive - Jönköpings kommun"
MED = re.compile(r"Gamla nationella prov|Kursprov och prövning|Samlade NP-uppgifter|Gammalt kursprov", re.I)
UT = re.compile(r"lösning|bedömning|facit|muntlig|elevlösning|Arkiv", re.I)
ut = []
for amne in ("Matematik", "Fysik"):
    for dp, dn, fn in os.walk(os.path.join(ROT, amne)):
        for f in fn:
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, ROT)
            if not MED.search(rel) or UT.search(rel) or f.startswith("~$"):
                continue
            try:
                if f.lower().endswith(".pdf"):
                    d = pymupdf.open(p)
                    text = "\n".join(s.get_text() for s in d)
                elif f.lower().endswith(".docx"):
                    text = "\n".join(x.text for x in docx.Document(p).paragraphs)
                else:
                    continue
            except Exception as e:
                print("FEL", rel, e); continue
            kurs = rel.split(os.sep)[1]
            ut.append({"fil": rel, "kurs": kurs, "text": text})
json.dump(ut, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in ut:
    print(len(x["text"]), x["fil"])
print(len(ut), "filer", sum(len(x["text"].split()) for x in ut), "ord")
