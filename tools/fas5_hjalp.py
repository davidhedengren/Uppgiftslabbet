r"""Gemensamma byggstenar för kvalitetslyftets fas 5 (redaktionell granskning, 2026-12-16).

Ett byggskript per område definierar funktioner u_<id> som tar den gamla uppgiften och returnerar de fält som ändras.
`kor` skriver in ändringarna textuellt i bankfilen, kontrollerar att alla andra uppgifter är oförändrade och sätter
markeringen `ändrad`. Mönstret kommer från tools/bygg-pilot-kpi-damm-2026-12-16.py och
tools/bygg-fas5-ma1-forandringsfaktor-2026-12-16.py.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from a_uppgifter_hjalp import p, facit, delad  # noqa: E402

MARKERING = 'kvalitetslyft fas 5 2026-12-16'
BOK = 'abcdefgh'


def lika(a, b):
    assert a == b, (a, b)


def nara(a, b, tol=1e-6):
    assert abs(a - b) <= tol, (a, b)


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften än den som lästes."""
    assert fras in g['t'], (g['id'], fras)


def enkel(steg, svar, ledtrad=None, t=None, **ovrigt):
    d = dict(s=facit(steg, svar), **ovrigt)
    if t is not None:
        d['t'] = t if t.startswith('<p>') else p(t)  # färdiga stycken slås inte in en gång till
    if ledtrad is not None:
        d['ledtrad'] = p(ledtrad)
    return d


def flerdel(delar, intro=None, ledtrad=None, g=None, byt=(), **ovrigt):
    """delar: (fråga, steg, svar, ledtråd, tillägg i delkortet[, extra fält i delkortet]).

    Med intro skrivs uppgiftstexten och delkortens texter om. Med byt (och g) ersätts fraser i de gamla texterna.
    Annars behålls alla uppgiftstexter."""
    d = dict(s=delad([facit(dl[1], dl[2]) for dl in delar]), **ovrigt)
    if ledtrad is not None:
        d['ledtrad'] = p(ledtrad)
    if intro is not None:
        d['t'] = p(intro) + p('<br>'.join(f'{BOK[i]}) {dl[0]}' for i, dl in enumerate(delar)))
    elif byt:
        t = g['t']
        for gammal, ny in byt:
            assert gammal in t, (g['id'], gammal)
            t = t.replace(gammal, ny)
        d['t'] = t
    d['delar'] = []
    for i, dl in enumerate(delar):
        fr, steg, svar, lt, tillagg = dl[:5]
        dd = dict(s=facit(steg, svar), ledtrad=p(lt))
        if intro is not None:
            dd['t'] = p(intro) + p(fr) + tillagg
        elif byt:
            t = g['spelDelar'][i]['t']
            for gammal, ny in byt:
                t = t.replace(gammal, ny)
            dd['t'] = t
        if len(dl) > 5:
            dd.update(dl[5])
        d['delar'].append(dd)
    return d


def ers(g, **par):
    r"""Byt text i facit. Nyckeln `_` gäller facit i en uppgift utan delar, `a`, `b` … gäller delfacit. I uppgifter med
    delar byggs huvudfacit om av delfacit, eftersom de gamla huvudfacit ibland hade andra radbrytningar än delarna.
    Varje gammal text måste finnas exakt en gång där den byts."""
    if '_' in par:
        assert not g.get('spelDelar'), g['id']
        s = g['s']
        for o, n in par['_']:
            assert s.count(o) == 1, (g['id'], o)
            s = s.replace(o, n)
        return dict(s=s)
    delar = [{} for _ in g['spelDelar']]
    for et, byten in par.items():
        i = 'abcdefgh'.index(et)
        d = g['spelDelar'][i]['s']
        for o, n in byten:
            assert d.count(o) == 1, (g['id'], et, o)
            d = d.replace(o, n)
        delar[i]['s'] = d
    nya = [dd.get('s', gd['s']) for dd, gd in zip(delar, g['spelDelar'])]
    assert all(x.startswith('<div class="facit-v2 facit-stegvis"><ol') for x in nya), g['id']
    return dict(s=delad(nya), delar=delar)


def rub(gammal, ny):
    return (f'<p class="facit-rubrik">{gammal}</p>', f'<p class="facit-rubrik">{ny}</p>')


def lt_delar(g, **lt):
    """Nya ledtrådar för de namngivna delkorten; övriga lämnas orörda. Huvudledtråden byggs om av delarnas ledtrådar."""
    delar, rader = [], []
    for d in g['spelDelar']:
        e = d['etikett']
        if e in lt:
            delar.append(dict(ledtrad=p(lt[e])))
            text = lt[e]
        else:
            delar.append({})
            gammal = d['ledtrad']
            assert gammal.startswith('<p>') and gammal.endswith('</p>') and gammal.count('<p>') == 1, (g['id'], e)
            text = gammal[3:-4]
        rader.append(f'<p><strong>{e})</strong> {text}</p>')
    return dict(ledtrad=''.join(rader), delar=delar)


def delf(g, *delar):
    """Nya facit (och ledtrådar) per del: (steg, svar) eller (steg, svar, ledtråd). Uppgifter med delkort får nya
    delfacit och ett huvudfacit byggt av dem. Uppgifter utan delkort får ett delat huvudfacit a), b) …"""
    facitlista = [facit(d[0], d[1]) for d in delar]
    ut = dict(s=delad(facitlista))
    if not g.get('spelDelar'):
        assert not any(len(d) > 2 for d in delar), g['id']
        return ut
    assert len(delar) == len(g['spelDelar']), g['id']
    lt = {gd['etikett']: d[2] for d, gd in zip(delar, g['spelDelar']) if len(d) > 2}
    if lt:
        ut.update(lt_delar(g, **lt))
    else:
        ut['delar'] = [{} for _ in delar]
    for dd, fs in zip(ut['delar'], facitlista):
        dd['s'] = fs
    return ut


def utan_fras(g, fras, kg):
    """Flytta en svarsinstruktion ur uppgiftstexten och delkortens texter till kgInstruktion i delkorten."""
    assert g['t'].count(fras) == 1, (g['id'], fras)
    ut = dict(t=g['t'].replace(fras, ''))
    if g.get('spelDelar'):
        ut['delar'] = []
        for d in g['spelDelar']:
            assert d['t'].count(fras) == 1 and not d.get('kgInstruktion'), (g['id'], d['etikett'])
            ut['delar'].append(dict(t=d['t'].replace(fras, ''), kgInstruktion=kg))
    else:
        assert not g.get('kgInstruktion'), g['id']
        ut['kgInstruktion'] = kg
    return ut


def sla_ihop(*dicts):
    """Slå ihop ändringsdictar; delkortslistor slås ihop del för del."""
    ut = {}
    for d in dicts:
        for k, v in d.items():
            if k == 'delar' and 'delar' in ut:
                ut['delar'] = [dict(a, **b) for a, b in zip(ut['delar'], v)]
            else:
                assert k not in ut, k
                ut[k] = v
    return ut


def span(src, uid, med_form=False):
    """Uppgiftens start och slut i bankfilen, och om den står kompakt på en rad (som en del av Ma2-banken)."""
    nyckel = f'"id": "{uid}"'
    kompakt = src.count(nyckel) == 0
    if kompakt:
        nyckel = f'"id":"{uid}"'
    assert src.count(nyckel) == 1, uid
    pos = src.index(nyckel)
    start = src.rindex('{', 0, pos)
    dec = json.JSONDecoder()
    while True:
        # Id:t står inte alltid först i objektet: gå bakåt tills objektet som innehåller nyckeln har rätt id.
        try:
            obj, slut = dec.raw_decode(src, start)
            if isinstance(obj, dict) and obj.get('id') == uid and slut > pos:
                break
        except json.JSONDecodeError:
            pass
        start = src.rindex('{', 0, start)
    return (start, slut, kompakt) if med_form else (start, slut)


def hart_mellanslag(v):
    """Tusentalsavgränsare i löptext blir hårt mellanslag. Taggar och formler rörs inte."""
    if not isinstance(v, str):
        return v
    delar = re.split(r'(<[^>]*>|\\\(.*?\\\)|\\\[.*?\\\])', v)
    return ''.join(d if d.startswith(('<', '\\(', '\\[')) else re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', d)
                   for d in delar)


TEXTFALT = ('t', 's', 'ledtrad', 'kgInstruktion', 'fraga')


def ny_uppgift(gammal, fn):
    andr = fn(gammal)
    delar = andr.pop('delar', None)
    q = json.loads(json.dumps(gammal))
    for k, v in andr.items():
        if v is None:
            q.pop(k, None)
        else:
            q[k] = hart_mellanslag(v) if k in TEXTFALT else v
    if delar is not None:
        assert len(delar) == len(q['spelDelar']), gammal['id']
        for dq, dd in zip(q['spelDelar'], delar):
            for k, v in dd.items():
                if v is None:
                    dq.pop(k, None)
                else:
                    dq[k] = hart_mellanslag(v) if k in TEXTFALT else v
    # Tusentalsavgränsare i uppgiftstexten blir hårda mellanslag även när texten inte skrivs om (2 400 bröts över två rader).
    q['t'] = hart_mellanslag(q.get('t'))
    for dq in q.get('spelDelar', []):
        for k in ('t', 'fraga'):  # Ma2-delkort har sin fråga i `fraga` och ingen `t`
            if k in dq:
                dq[k] = hart_mellanslag(dq[k])
    q['ändrad'] = MARKERING
    return q


def andringar(ns):
    """u_3_05 → '3.05' för alla funktioner i byggskriptets namnrymd."""
    return {k[2:].replace('_', '.'): v for k, v in ns.items() if re.fullmatch(r'u_\d+_\d+', k)}


def kor(fil, omr, ANDRINGAR, skriv):
    path = HERE.parent / fil
    src = path.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    antal = 0
    for uid, fn in ANDRINGAR.items():
        g = finns[uid]
        assert g['omr'] == omr, uid
        if g.get('ändrad') == MARKERING:
            continue
        q = ny_uppgift(g, fn)
        a, b, kompakt = span(src, uid, med_form=True)
        if kompakt:
            src = src[:a] + json.dumps(q, ensure_ascii=False, separators=(',', ':')) + src[b:]
        else:
            rad = src[src.rfind('\n', 0, a) + 1:a]
            indrag = rad[:len(rad) - len(rad.lstrip())]
            if '\n' in src[a:b]:
                # Flerradigt objekt, även när det börjar efter '},' på föregående objekts sista rad (som 1.33 i Ma2).
                src = src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag) + src[b:]
            elif rad.strip():
                # Objektet står mitt på en rad med andra objekt (som 1.172 i Ma2): skriv det på en rad i samma stil.
                src = src[:a] + json.dumps(q, ensure_ascii=False) + src[b:]
            else:
                src = src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag) + src[b:]
        antal += 1
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert [q['id'] for q in ut] == [q['id'] for q in bank]
    for q0, q1 in zip(bank, ut):
        if q0['id'] not in ANDRINGAR:
            assert q0 == q1, q0['id']
    print(f'{len(ANDRINGAR)} uppgifter, {antal} ändrade')
    if skriv:
        with open(path, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', fil)
