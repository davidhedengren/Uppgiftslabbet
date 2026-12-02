"""Pedagogiska vägval och förklaringar beräknade från elevens faktiska karta."""

import json
import re
from functools import cache
from pathlib import Path
from xml.etree import ElementTree as ET

import ai_sokalgoritmer as A


@cache
def kartval():
    return json.loads(
        Path(__file__).with_name("ai-labyrintval.json").read_text(encoding="utf-8")
    )


def vald_karta(id_):
    fall = kartval()[id_]
    return fall["rows"], [(ord(k[0]) - 65, int(k[1:]) - 1) for k in fall["markers"]]


def las_karta(svg):
    figur = ET.fromstring(svg)
    plattor = [e for e in figur if e.get("rx") == "4" and e.get("stroke") == "#1d2743"]
    sida = int(plattor[0].get("width"))
    x0, y0 = (
        min(int(e.get("x")) for e in plattor),
        min(int(e.get("y")) for e in plattor),
    )

    def position(e):
        return (int(e.get("y")) - y0) // sida, (int(e.get("x")) - x0) // sida

    farger = {
        "#334155": "#",
        "#fff": ".",
        "#bfdbfe": ".",
        "#22a05a": "S",
        "#d94343": "G",
        "#d6b98c": "3",
        "#c4d7ef": "4",
        "#f4ba88": "5",
    }
    celler = {position(e): farger[e.get("fill")] for e in plattor}
    bokstaver = {}
    for e in figur:
        if not e.tag.endswith("}text") or not e.text or position(e) not in celler:
            continue
        if e.text.isdigit():
            celler[position(e)] = e.text
        elif re.fullmatch("[A-Z]", e.text):
            bokstaver[e.text] = position(e)
    rader, kolumner = max(r for r, c in celler) + 1, max(c for r, c in celler) + 1
    return [
        "".join(celler[r, c] for c in range(kolumner)) for r in range(rader)
    ], bokstaver


def vagval(p, q):
    for i, (a, b) in enumerate(zip(p, q)):
        if a != b:
            return tuple(map(A.cname, (p[i - 1], a, b)))
    return None


def vagbild(rows, jamfor_djup):
    """Två kartor med samma orientering. På sökkartorna syns även besök utanför vägen."""
    start, mal = A.parse(rows)
    par = (
        (("BFS", A.bfs(rows)), ("DFS", A.dfs(rows)))
        if jamfor_djup
        else (("Girig bäst först", A.greedy(rows)), ("A*", A.astar(rows)))
    )
    bredd, hojd = len(rows[0]) * 22 + 22, len(rows) * 22 + 22
    block = []
    for metod, sokning in par:
        path = sokning["path"]
        besok = set(sokning["order"])
        steg = len(path) - 1
        matt = (
            f"{len(besok)} undersökta rutor"
            if jamfor_djup
            else f"kostnad {A.path_cost(rows, path)}"
        )
        titel = f"{metod} · {steg} steg · {matt}"
        lager = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {bredd} {hojd}" style="display:block;width:100%;height:auto" role="img" aria-label="{titel}"><title>{titel}</title>'
        ]
        siffror = []
        for c in range(len(rows[0])):
            lager.append(
                f'<text x="{29 + 22 * c}" y="12" text-anchor="middle" font-size="10">{c + 1}</text>'
            )
        for r, row in enumerate(rows):
            lager.append(
                f'<text x="8" y="{33 + r * 22}" text-anchor="middle" font-size="10">{chr(65 + r)}</text>'
            )
            for c, ch in enumerate(row):
                x, y = 18 + c * 22, 18 + r * 22
                fyll = {
                    "#": "#334155",
                    "3": "#d6b98c",
                    "4": "#c4d7ef",
                    "5": "#f4ba88",
                }.get(ch, "#fff")
                if jamfor_djup and (r, c) in besok:
                    fyll = "#cde8ed"
                if (r, c) in (start, mal):
                    fyll = "#22a05a" if (r, c) == start else "#d94343"
                lager.append(
                    f'<rect x="{x}" y="{y}" width="21" height="21" rx="2" fill="{fyll}" stroke="#64748b" stroke-width=".65"/>'
                )
                if ch.isdigit():
                    siffror.append(
                        f'<text x="{x + 17}" y="{y + 8}" text-anchor="middle" font-size="8" font-weight="bold">{ch}</text>'
                    )
        punkter = " ".join(f"{28 + c * 22},{28 + r * 22}" for r, c in path)
        lager.append(
            f'<polyline points="{punkter}" fill="none" stroke="#183659" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
        )
        block.append(
            '<div style="flex:1 1 155px;max-width:235px"><strong style="display:block">'
            + metod
            + f'</strong><span style="display:block">{steg} steg · {matt}</span>'
            + "".join(lager + siffror)
            + "</svg></div>"
        )
    led = (
        "Den mörka linjen visar vägen till mål. Ljusblå rutor undersöktes under sökningen."
        if jamfor_djup
        else "Den mörka linjen visar vägen till mål. Siffrorna anger kostnaden för att gå in i terrängrutorna."
    )
    return (
        '<figure class="labyrintvagar" style="margin:0.65em 0;color:#162438;background:#fff;padding:0.6em"><div style="display:flex;flex-wrap:wrap;gap:1em">'
        + "".join(block)
        + "</div><figcaption>"
        + led
        + "</figcaption></figure>"
    )


def tillampning(u):
    """Jämförelsebild eller jämförelserad i facit. Inga extra frågor: ”Att fundera på” i uppgiften och ”Pröva på kartan” i
    facit var malltext och är borttagna (användarbeslut 2026-12-01 och 2026-12-02)."""
    intro = u["spelIntro"]
    if "Labyrint med" not in intro:
        return
    rows, _ = las_karta(re.search(r"<svg.*?</svg>", intro)[0])
    nytt = re.sub(r'<p class="labyrintfokus">.*?</p>', "", intro)
    assert intro in u["t"], u["id"]
    u["t"] = u["t"].replace(intro, nytt, 1)
    u["spelIntro"] = nytt

    kost = any(ch.isdigit() for row in rows for ch in row)
    # BFS och DFS sida vid sida. 1.104 har terräng och jämför i stället girig bäst först och A*
    # (gånglabyrinterna 2026-12-01, bygg-ai-gangar-2026-12-01.py).
    bfsdfs = u["id"].startswith("1.") and not kost
    djup = u["id"] in kartval() and bfsdfs
    block = ""
    if djup or (kost and A.greedy(rows)["cost"] > A.ucs_grid(rows)[0]):
        block = vagbild(rows, djup)
    elif bfsdfs and u["id"] not in ("1.105", "1.106"):  # öppna rutnät, frågorna handlar om R · C och avstånd
        delar = [
            f"{namn}: {len(x['order'])} undersökta rutor, {len(x['path']) - 1} steg."
            for namn, x in (("BFS", A.bfs(rows)), ("DFS", A.dfs(rows)))
        ]
        block = '<p class="labyrintjamforelse">' + " ".join(delar) + "</p>"

    def placera(html, block):
        html = re.sub(
            r'<figure class="labyrintvagar".*?</figure>|<p class="labyrintjamforelse">.*?</p>',
            "",
            html,
        )
        html = re.sub(
            r'<p class="labyrintprov">.*?</p>(?:<details class="labyrintforklaring">.*?</details>|<p class="labyrintforklaring">.*?</p>)',
            "",
            html,
        )
        svar = list(re.finditer(r'<p class="facit-svar">.*?</p>', html))
        assert svar, u["id"]
        pos = svar[-1].end()
        return html[:pos] + block + html[pos:]

    # Bara sist: ett tidigare delkorts facit får inte avslöja svaret på en senare fråga.
    for d in u["spelDelar"]:
        d["s"] = placera(d["s"], block if d is u["spelDelar"][-1] else "")
    u["s"] = placera(u["s"], block)
