import re, collections, statistics, sys
sys.argv = [sys.argv[0], "fraser1.py"]
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import jamfor_sprak as J

def meningar(t):
    t = re.sub(r"\b([a-zA-Z])\)\s", " ", t)
    return [m.strip() for m in re.split(r"(?<=[.?!])\s+(?=[A-ZÅÄÖ])", t) if len(m.split()) >= 2]

for k, v in J.K.items():
    ms = [m for t in v for m in meningar(t)]
    lang = [len(m.split()) for m in ms]
    fr = sum(m.endswith("?") for m in ms)
    upp = [len(t.split()) for t in v if len(t.split()) >= 3]
    print(f"\n## {k}: {len(ms)} meningar, medel {statistics.mean(lang):.1f} ord/mening, median {statistics.median(lang)}, "
          f"andel frågor {100*fr/len(ms):.0f} %, andel meningar över 25 ord {100*sum(l>25 for l in lang)/len(lang):.0f} %, "
          f"median ord per uppgift {statistics.median(upp)}")
    c = collections.Counter(" ".join(m.split()[:2]) for m in ms)
    print("   ", "; ".join(f"{a} {100*n/len(ms):.1f}" for a, n in c.most_common(40)))
