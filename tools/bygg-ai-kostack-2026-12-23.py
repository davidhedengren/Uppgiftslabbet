"""AI-banken 2026-12-23: påfyllnad i Köer och stackar (1.120–1.129).

Användaren bad om påfyllnad i Kö och stack, som hade 50 kort på nivå 1–2 och inga A-uppgifter. Tio uppgifter med egna
sammanhang och olika representationer: pannkakor på en tallrik, tennisrör, telefonkö, ett ord som vänds, kontroll av
parenteser, webbläsarens bakåt- och framåtknapp, en budbil, en kö byggd av två stackar, kön och stacken mitt i en
sökning och en kassakö i en tabell. De flesta delkort är E, några C, och tre delkort är A (värdera och generalisera).

Varje svar räknas fram med en liten simulering av kön eller stacken nedan, och skriptet stoppar om det handskrivna
svaret skiljer sig. Kör sedan bygg-ai-omgruppering-2026-11-11.py och bygg-ai-nivaer-2026-11-11.py, som behåller
nivåerna härifrån. Idempotent; torrkörning utan --skriv. Test: tools/ai-kostack-2026-12-23.test.js.
"""
import importlib.util
import json
import os
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ai_figurer import box_queue, box_stack  # noqa: E402

_spec = importlib.util.spec_from_file_location('am', os.path.join(HERE, 'bygg-ai-agenter-miljoer-2026-12-01.py'))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)
p, step, alt, val, bas, uppgift = M.p, M.step, M.alt, M.val, M.bas, M.uppgift
BANK = os.path.join(HERE, '..', 'uppgifterai.js')
F_STEG, F_TEORI = 'Kö och stack steg för steg', 'Kö, stack och sökning i teorin'
KG_ORD = 'Skriv bokstäverna i ordning, åtskilda med kommatecken.'


def tal(fraga, svar, steg, led, niva='E', tn=1, papper=None):
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'numeriskt', 'rättSvar': svar, 'tolerans': 0, 'svarFormat': 'numeriskt', 'svarEnhet': None}
    return dict(d=d, steg=steg, svar=f'{svar}.', papper=papper or fraga)


def ordning(fraga, ratt, steg, led, niva='E', tn=2, papper=None, kg=KG_ORD, svar=None):
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'kort_text', 'rättSvar': ', '.join(ratt), 'tolerans': None, 'svarFormat': 'namnordning',
         'svarEnhet': None, 'kgInstruktion': kg}
    return dict(d=d, steg=steg, svar=svar or ', '.join(ratt) + '.', papper=papper or fraga)


def stack_kor(start, steg):
    """start nerifrån och upp; steg: ('in', x) eller ('ut',). Ger (uttagna, stacken nerifrån och upp)."""
    s, ut = list(start), []
    for x in steg:
        if x[0] == 'in':
            s.append(x[1])
        else:
            ut.append(s.pop())
    return ut, s


def ko_kor(start, steg):
    q, ut = deque(start), []
    for x in steg:
        if x[0] == 'in':
            q.append(x[1])
        else:
            ut.append(q.popleft())
    return ut, list(q)


IN = lambda *xs: [('in', x) for x in xs]  # noqa: E731
UT = lambda n=1: [('ut',)] * n  # noqa: E731


# ======================================================================================== uppgifterna

def u_pannkakor():
    ut1, s1 = stack_kor([], IN('A', 'B', 'C', 'D') + UT())
    assert ut1 == ['D']
    ut2, s2 = stack_kor(s1, IN('E') + UT(2))
    assert ut2 == ['E', 'C'] and s2 == ['A', 'B']
    intro = box_stack(['A', 'B', 'C', 'D'], 'Tallrik med pannkakorna A, B, C och D nerifrån och upp.') + p(
        'Pappa steker pannkakor och lägger varje ny pannkaka överst på tallriken. Pannkakorna heter A, B, C och D i den '
        'ordning de stektes. Barnen tar alltid den översta pannkakan.')
    return uppgift('1.120', F_STEG, intro, [
        val('Ali tar den första pannkakan. Vilken pannkaka får Ali?', [
            alt('Pannkaka D', True, 'D stektes sist och ligger överst, så den tas först.'),
            alt('Pannkaka A', False, 'A stektes först och ligger längst ned. Den tas sist.'),
            alt('Pannkaka B', False, 'B ligger näst längst ned under C och D.'),
            alt('Pannkaka C', False, 'C ligger under D, så D måste tas först.')],
            [step('Överst ligger den som stektes sist', 'D lades sist på tallriken och tas därför först.')],
            'Vilken pannkaka lades sist på tallriken?', tn=1),
        ordning('Sedan steker pappa pannkakan E, och Bea och Cleo tar var sin pannkaka. Vilka pannkakor får de, i '
                'ordning?', ['E', 'C'],
                [step('E läggs överst', 'Tallriken har nu A, B, C och E nerifrån och upp.'),
                 step('Två uttag', 'Bea tar E och Cleo tar C.')],
                'Lägg E överst på tallriken och ta sedan de två översta.', tn=1,
                svar='Bea får E och Cleo får C.'),
        val('Vilken pannkaka äts sist, om pappa inte steker fler?', [
            alt('Pannkaka A', True, 'A stektes först och ligger längst ned, under alla andra.'),
            alt('Pannkaka B', False, 'B ligger ovanpå A och tas före A.'),
            alt('Pannkaka E', False, 'E har redan ätits av Bea.'),
            alt('Pannkaka D', False, 'D åt Ali redan först.')],
            [step('Kvar på tallriken', 'A och B ligger kvar, med B överst.'),
             step('Sist', 'B tas före A, så A äts sist. Den som läggs in först tas ut sist i en stack.')],
            'Vilka pannkakor ligger kvar, och vilken av dem ligger längst ned?', tn=2),
    ], 'Tallriken fungerar som en stack: den som läggs på sist tas först.', ['begrepp', 'procedur'], omr='ko_stack')


def ror_svg():
    def ror(x, botten, bollar, rubrik):
        ut = [f'<text x="{x + 30}" y="18" text-anchor="middle" font-size="14" fill="#111827">{rubrik}</text>',
              f'<line x1="{x}" y1="30" x2="{x}" y2="200" stroke="#334155" stroke-width="3"/>',
              f'<line x1="{x + 60}" y1="30" x2="{x + 60}" y2="200" stroke="#334155" stroke-width="3"/>']
        if botten:
            ut.append(f'<line x1="{x - 1}" y1="200" x2="{x + 61}" y2="200" stroke="#334155" stroke-width="3"/>')
        for i, b in enumerate(bollar):  # nerifrån och upp
            cy = 174 - i * 52
            ut.append(f'<circle cx="{x + 30}" cy="{cy}" r="24" fill="#fde68a" stroke="#a16207" stroke-width="2"/>'
                      f'<text x="{x + 30}" y="{cy + 7}" text-anchor="middle" font-size="20" font-weight="bold" '
                      f'fill="#111827">{b}</text>')
        return ''.join(ut)
    pil = ('<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="#111827" stroke-width="2"/>'
           '<polygon points="{x},{yp} {xa},{yb} {xc},{yb}" fill="#111827"/>')
    inne = (ror(60, True, ['A', 'B', 'C'], 'Rör 1') + ror(250, False, ['A', 'B', 'C'], 'Rör 2')
            + '<text x="134" y="60" font-size="13" fill="#111827">in och ut</text>'
            + '<text x="324" y="60" font-size="13" fill="#111827">in</text>'
            + '<line x1="246" y1="201" x2="314" y2="201" stroke="#dc2626" stroke-width="4"/>'
            + '<text x="218" y="206" text-anchor="end" font-size="13" fill="#dc2626">spärr</text>'
            + '<text x="324" y="214" font-size="13" fill="#111827">ut</text>'
            + pil.format(x=314, y1=200, y2=224, yp=232, xa=308, xc=320, yb=222))
    t = 'Rör 1 är stängt nertill. Rör 2 har en spärr nertill. Bollarna A, B och C nerifrån och upp.'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 240" role="img" aria-label="{t}" '
            f'style="width:100%;max-width:400px;height:auto"><title>{t}</title>{inne}</svg>')


def u_tennisror():
    assert stack_kor(['A', 'B', 'C'], UT())[0] == ['C'] and ko_kor(['A', 'B', 'C'], UT())[0] == ['A']
    intro = ror_svg() + p('Bollarna A, B och C har lagts i två rör i den ordningen. Rör 1 är stängt nertill, så bollarna '
                          'tas ut uppifrån. Rör 2 är öppet nertill, men en spärr håller bollarna kvar tills den öppnas, '
                          'och då kommer en boll ut.')
    return uppgift('1.121', F_TEORI, intro, [
        val('Vilken boll kommer ut först ur rör 1?', [
            alt('Bollen C', True, 'C lades i sist och ligger överst, där bollarna tas ut.'),
            alt('Bollen A', False, 'A ligger i botten av rör 1 och kommer ut sist.'),
            alt('Bollen B', False, 'B ligger under C, så C måste ut först.'),
            alt('Alla kommer ut samtidigt', False, 'Röret är så smalt att bollarna kommer ut en i taget.')],
            [step('Uppifrån', 'I rör 1 tas bollarna ut åt samma håll som de läggs in. Den översta, C, kommer först.')],
            'Bollarna i rör 1 tas ut från samma ände som de läggs in.', tn=1),
        val('Vilken boll kommer ut först ur rör 2?', [
            alt('Bollen A', True, 'A lades i först och ligger längst ned, där rör 2 släpper ut bollarna.'),
            alt('Bollen C', False, 'C ligger överst, men rör 2 släpper ut bollarna nertill.'),
            alt('Bollen B', False, 'B ligger mellan A och C, så A kommer ut före B.'),
            alt('Ingen boll kommer ut', False, 'Rör 2 är öppet nertill, så en boll kommer ut när spärren öppnas.')],
            [step('Nertill', 'I rör 2 läggs bollarna in uppe och kommer ut nere. A ligger längst ned och kommer först.')],
            'I rör 2 läggs bollarna in i ena änden och kommer ut i den andra.', tn=1),
        val('Vilket rör fungerar som en stack?', [
            alt('Rör 1', True, 'Den boll som läggs in sist tas ut först, precis som i en stack.'),
            alt('Rör 2', False, 'I rör 2 kommer den boll ut först som lades in först. Det är en FIFO-kö.'),
            alt('Båda rören', False, 'Bara rör 1 ger ut den senast inlagda bollen först.'),
            alt('Inget av rören', False, 'Rör 1 ger ut den senast inlagda bollen först, och det är en stack.')],
            [step('Rör 1', 'Sist in, först ut: en stack.'),
             step('Rör 2', 'Först in, först ut: en FIFO-kö.')],
            'I vilket rör kommer den senast inlagda bollen ut först?', tn=2,
            papper='Vilket rör fungerar som en stack, och vilket fungerar som en FIFO-kö?'),
    ], 'Jämför vilken ände bollarna läggs in i och vilken ände de tas ut från.', ['begrepp'], omr='ko_stack')


def u_telefonko():
    plats = 6 - 2
    assert plats == 4
    intro = p('Du ringer till kundtjänst och får höra att du är nummer 6 i kön. Samtalen besvaras i den ordning de '
              'kom in.')
    return uppgift('1.122', F_STEG, intro, [
        tal('Två samtal besvaras. Vilket nummer i kön är du nu?', 4,
            [step('Två före dig försvinner', 'De två samtal som besvaras stod först i kön, före dig. 6 − 2 = 4.')],
            'Samtalen som besvaras tas från början av kön, där du inte står.', tn=1),
        tal('Sedan ringer tre personer till. Vilket nummer i kön är du då?', 4,
            [step('Nya samtal hamnar sist', 'I en FIFO-kö läggs nya samtal in sist, bakom dig.'),
             step('Din plats', 'Ingen hamnar före dig, så du är fortfarande nummer 4.')],
            'Var i kön hamnar de som ringer efter dig?', tn=2),
        tal('Hur många samtal besvaras sammanlagt innan ditt samtal besvaras, räknat från när du ringde?', 5,
            [step('Före dig', 'Som nummer 6 hade du 5 samtal före dig.'),
             step('Nya samtal', 'De som ringer senare hamnar bakom dig och påverkar inte. Svaret är 5.')],
            'Hur många stod före dig när du ringde, och kan någon hamna före dig senare?', tn=2),
    ], 'I en FIFO-kö hamnar nya samtal sist, så din plats påverkas bara av samtalen före dig.', ['procedur'],
        omr='ko_stack')


def u_vanda_ord():
    vand = lambda w: ''.join(stack_kor(list(w), UT(len(w)))[0])  # noqa: E731
    assert vand('ROBOT') == 'TOBOR' and vand('KAJAK') == 'KAJAK' and vand('STACK') == 'KCATS'
    assert ''.join(ko_kor(list('ROBOT'), UT(5))[0]) == 'ROBOT'
    intro = p('Ett program lägger in bokstäverna i ett ord i en stack, en i taget från vänster. Sedan tar det ut alla '
              'bokstäverna och skriver dem i den ordning de tas ut.')
    return uppgift('1.123', F_STEG, intro, [
        val('Vad skriver programmet för ordet ROBOT?', [
            alt('TOBOR', True, 'T lades in sist och tas ut först, och R lades in först och tas ut sist.'),
            alt('ROBOT', False, 'Så blir det med en FIFO-kö. En stack vänder ordningen.'),
            alt('RTOBO', False, 'T tas ut först, eftersom den lades in sist. R kommer sist.'),
            alt('TOBRO', False, 'Efter T kommer O, B, O och R, alltså hela ordet baklänges.')],
            [step('Stacken', 'R ligger längst ned och T överst.'),
             step('Uttagen', 'T tas ut först, sedan O, B, O och R. Programmet skriver TOBOR.')],
            'Den bokstav som läggs in sist tas ut först. Vilken bokstav i ROBOT läggs in sist?', tn=1),
        val('Vilket av orden blir samma ord efter programmet?', [
            alt('KAJAK', True, 'KAJAK stavas likadant baklänges, så programmet skriver KAJAK.'),
            alt('ROBOT', False, 'ROBOT blir TOBOR.'),
            alt('STACK', False, 'STACK blir KCATS.'),
            alt('Inget av dem', False, 'KAJAK stavas likadant baklänges och blir därför samma ord.')],
            [step('Programmet vänder ordet', 'Stacken ger ut bokstäverna i omvänd ordning.'),
             step('Samma baklänges', 'KAJAK läses likadant baklänges. ROBOT blir TOBOR och STACK blir KCATS.')],
            'Programmet skriver ordet baklänges. Vilket ord stavas likadant åt båda hållen?', tn=2,
            papper='Vilket av orden KAJAK, ROBOT och STACK blir samma ord efter programmet?'),
        val('Programmet använder i stället en FIFO-kö. Vad skriver det för ordet ROBOT?', [
            alt('ROBOT', True, 'R läggs in först och tas ut först, så ordningen ändras inte.'),
            alt('TOBOR', False, 'Så blir det med en stack. En FIFO-kö behåller ordningen.'),
            alt('OBOTR', False, 'R läggs in först och tas därför ut först.'),
            alt('TROBO', False, 'En FIFO-kö flyttar inte den sista bokstaven först.')],
            [step('Först in, först ut', 'R läggs in först och tas ut först. Ordningen ändras inte.'),
             step('Svaret', 'Programmet skriver ROBOT.')],
            'I en FIFO-kö tas bokstäverna ut i samma ordning som de läggs in.', tn=2),
    ], 'En stack vänder ordningen, men en FIFO-kö behåller den.', ['procedur', 'begrepp'], omr='ko_stack')


def parentes(s):
    """Ger (ok, index för första felet eller None, stacken efter varje tecken)."""
    par, st, hist = {')': '(', ']': '['}, [], []
    for i, c in enumerate(s):
        if c in '([':
            st.append(c)
        else:
            if not st or st.pop() != par[c]:
                return False, i, hist
        hist.append(list(st))
    return (not st), (None if not st else len(s)), hist


def u_parenteser():
    ok, _, hist = parentes('([()])')
    assert ok and hist[2] == ['(', '[', '(']
    ok2, fel, _ = parentes('([)]')
    assert not ok2 and fel == 2
    for s, r in (('([])', True), ('(]', False), ('(()', False), ('[()]', True)):
        assert parentes(s)[0] == r
    intro = p('Ett program kontrollerar att parenteserna i en formel står rätt. Det läser tecknen från vänster. En '
              'vänsterparentes ( eller [ läggs i en stack. Vid en högerparentes tas den översta parentesen ut, och den '
              'måste vara av samma sort. Annars har programmet hittat ett fel.')
    return uppgift('1.124', F_TEORI, intro, [
        val('Programmet läser ( [ ( ) ] ). Vilken parentes ligger överst i stacken efter de tre första tecknen?', [
            alt('Den runda parentesen (', True, 'Stacken innehåller ( [ ( nerifrån och upp, så den tredje, (, ligger '
                'överst.'),
            alt('Hakparentesen [', False, '[ ligger i mitten. Den tredje parentesen, (, lades ovanpå.'),
            alt('Stacken är tom', False, 'Alla tre tecknen är vänsterparenteser, så alla ligger kvar i stacken.'),
            alt('Högerparentesen )', False, 'Högerparenteser läggs aldrig i stacken.')],
            [step('Tre vänsterparenteser', '(, [ och ( läggs in i den ordningen.'),
             step('Överst', 'Den senast inlagda, (, ligger överst.')],
            'Alla tre tecknen är vänsterparenteser. Vilken lades in sist?', tn=1),
        val('Programmet läser ( [ ) ]. Vid vilket tecken hittar det felet?', [
            alt('Vid det tredje tecknet, )', True, 'Överst ligger [, men ) behöver en (. Sorterna stämmer inte.'),
            alt('Vid det fjärde tecknet, ]', False, 'Felet upptäcks redan vid ), eftersom [ ligger överst.'),
            alt('Vid det andra tecknet, [', False, 'En vänsterparentes läggs bara i stacken och ger aldrig fel.'),
            alt('Formeln står rätt', False, 'Parenteserna stängs i fel ordning: [ öppnades sist och måste stängas före (.')],
            [step('Två vänsterparenteser', '( och [ läggs i stacken. [ ligger överst.'),
             step('Det tredje tecknet', ') tar ut [, som inte är samma sort. Felet hittas vid det tredje tecknet.')],
            'Vilken parentes ligger överst när programmet kommer till den första högerparentesen?', niva='C', tn=3,
            papper='Programmet läser ( [ ) ]. Vid vilket tecken hittar det felet?'),
        val('Varför använder programmet en stack och inte en FIFO-kö?', [
            alt('Den parentes som öppnades senast måste stängas först', True,
                'En stack ger ut den senast inlagda parentesen, och det är just den som nästa högerparentes ska '
                'stänga.'),
            alt('En stack rymmer fler tecken än en FIFO-kö', False,
                'Båda kan rymma lika många tecken. Skillnaden är i vilken ordning de tas ut.'),
            alt('En FIFO-kö kan inte innehålla parenteser', False, 'En FIFO-kö kan innehålla vilka tecken som helst.'),
            alt('Den parentes som öppnades först måste stängas först', False,
                'I ( [ ] ) stängs [ före (, fast ( öppnades först. Det är den senast öppnade som stängs först.')],
            [step('Hur parenteser stängs', 'I ( [ ] ) stängs [ först, fast den öppnades sist.'),
             step('Stacken passar', 'En stack ger alltid ut den senast inlagda parentesen. En FIFO-kö skulle ge ut (, '
                  'och då skulle programmet säga att den korrekta formeln är fel.')],
            'Tänk på formeln ( [ ] ). Vilken parentes måste stängas först, den som öppnades först eller sist?',
            niva='A', tn=4, papper='Varför använder programmet en stack och inte en FIFO-kö?'),
    ], 'Den senast öppnade parentesen ska stängas först. Det är samma ordning som i en stack.',
        ['procedur', 'resonemang'], omr='ko_stack')


def u_webblasare():
    bak, fram, visas = [], [], None
    for sida in 'ABCD':
        if visas:
            bak.append(visas)
        visas, fram = sida, []
    assert bak == ['A', 'B', 'C'] and visas == 'D'
    for _ in range(2):
        fram.append(visas)
        visas = bak.pop()
    assert visas == 'B' and fram == ['D', 'C'] and bak == ['A']
    bak.append(visas)
    visas, fram = 'E', []
    assert bak == ['A', 'B'] and fram == []
    intro = p('En webbläsare sparar sidorna i två stackar. När du går till en ny sida läggs sidan du lämnar i '
              'bakåtstacken, och framåtstacken töms. När du trycker på bakåtknappen läggs sidan du lämnar i '
              'framåtstacken, och den översta sidan i bakåtstacken tas ut och visas. Du besöker sidorna A, B, C och D '
              'i den ordningen.')
    return uppgift('1.125', F_STEG, intro, [
        ordning('Vilka sidor ligger i bakåtstacken när D visas? Skriv dem nerifrån och upp.', ['A', 'B', 'C'],
                [step('Varje ny sida', 'När du går till B läggs A i bakåtstacken, sedan B och sedan C.'),
                 step('Bakåtstacken', 'A, B och C nerifrån och upp. D visas och ligger inte i någon stack.')],
                'Vilka sidor har du lämnat när du kommer till D?', tn=2,
                kg='Skriv bokstäverna nerifrån och upp, åtskilda med kommatecken.'),
        val('Du trycker på bakåtknappen två gånger. Vilken sida visas då?', [
            alt('Sidan B', True, 'Första trycket visar C och det andra B.'),
            alt('Sidan C', False, 'C visas efter det första trycket. Det andra trycket går till B.'),
            alt('Sidan A', False, 'A ligger längst ned i bakåtstacken och visas först efter tre tryck.'),
            alt('Sidan D', False, 'D lämnas vid det första trycket och läggs i framåtstacken.')],
            [step('Första trycket', 'D läggs i framåtstacken, och C tas ut ur bakåtstacken och visas.'),
             step('Andra trycket', 'C läggs i framåtstacken, och B tas ut och visas.')],
            'Varje tryck tar ut den översta sidan i bakåtstacken.', tn=2),
        val('Sedan klickar du på en länk till sidan E. Vad finns då i framåtstacken?', [
            alt('Ingenting, den är tom', True, 'När du går till en ny sida töms framåtstacken.'),
            alt('Sidorna D och C', False, 'D och C låg där före klicket, men en ny sida tömmer framåtstacken.'),
            alt('Sidan B', False, 'B läggs i bakåtstacken när du lämnar den, inte i framåtstacken.'),
            alt('Sidan E', False, 'E är sidan som visas och ligger inte i någon stack.')],
            [step('Före klicket', 'Framåtstacken innehöll D och C, och bakåtstacken innehöll A.'),
             step('En ny sida', 'B läggs i bakåtstacken, och framåtstacken töms. Den är tom.')],
            'Läs regeln för vad som händer när du går till en ny sida.', niva='C', tn=3),
    ], 'Bakåt- och framåtknappen fungerar med två stackar, en för varje håll.', ['procedur'], omr='ko_stack')


def u_budbil():
    last = ['C', 'B', 'A']
    assert stack_kor(last, UT(3))[0] == ['A', 'B', 'C']
    assert stack_kor(['A', 'B', 'C'], UT())[0] == ['C']  # A ligger innerst
    intro = p('En budbil har bara en dörr, längst bak. Paketen står i en rad från förarhytten till dörren, och ett '
              'paket kan bara tas ut om inget annat paket står i vägen. Bilen lämnar ett paket i A, sedan ett i B och '
              'sist ett i C.')
    return uppgift('1.126', F_TEORI, intro, [
        ordning('I vilken ordning ska paketen lastas, så att inget paket behöver flyttas?', ['C', 'B', 'A'],
                [step('Närmast dörren', 'A:s paket tas ut först och måste stå närmast dörren. Det lastas sist.'),
                 step('Lastordningen', 'C:s paket lastas först, sedan B:s och sist A:s.')],
                'Det paket som ska ut först måste lastas sist.', tn=2,
                kg='Skriv bokstäverna i den ordning paketen lastas, åtskilda med kommatecken.'),
        tal('Föraren lastar i ordningen A, B, C. Hur många paket måste flyttas undan vid det första stoppet?', 2,
            [step('Innerst', 'A:s paket lastades först och står längst in.'),
             step('Ivägen', 'B:s och C:s paket står mellan A:s paket och dörren. 2 paket måste flyttas.')],
            'Var står A:s paket om det lastades först?', tn=2),
        val('En annan bil har dörrar både fram och bak. Paketen lastas bak och tas ut fram. Vilken datastruktur '
            'liknar den bilen?', [
                alt('En FIFO-kö', True, 'Paketet som lastas först kommer ut först, i andra änden.'),
                alt('En stack', False, 'I en stack tas den senast inlagda ut först. Här tas den först inlagda ut först.'),
                alt('En prioritetskö', False, 'Paketen tas ut i lastordning, inte efter något värde.'),
                alt('Ingen datastruktur', False, 'Bilen fungerar precis som en FIFO-kö: först in, först ut.')],
            [step('Två dörrar', 'Paketen läggs in i ena änden och tas ut i den andra.'),
             step('Först in, först ut', 'Det är en FIFO-kö. Då ska paketen lastas i ordningen A, B, C.')],
            'Tas det först lastade eller det sist lastade paketet ut först?', tn=1),
    ], 'En bil med en dörr fungerar som en stack: det som lastas sist tas ut först.', ['begrepp', 'resonemang'],
        omr='ko_stack')


def tva_stackar(ops):
    inn, ut_, utt, flytt = [], [], [], []
    for x in ops:
        if x[0] == 'in':
            inn.append(x[1])
        else:
            if not ut_:
                while inn:
                    ut_.append(inn.pop())
                flytt.append(list(reversed(ut_)))  # uppifrån och ned
            utt.append(ut_.pop())
    return utt, flytt


def u_tva_stackar():
    ops = IN('A', 'B', 'C') + UT() + IN('D') + UT(3)
    utt, flytt = tva_stackar(ops)
    assert utt == ['A', 'B', 'C', 'D'] and flytt[0] == ['A', 'B', 'C'] and utt == ko_kor([], ops)[0]
    intro = p('Ett program har två stackar, IN och UT. Lägg in: noden läggs överst i IN. Ta ut: om UT är tom flyttas '
              'först alla noder från IN till UT, en i taget med den översta först. Sedan tas den översta noden i UT ut. '
              'Programmet gör stegen: lägg in A, B och C → ta ut en nod → lägg in D → ta ut tre noder.')
    return uppgift('1.127', F_STEG, intro, [
        ordning('Vilka noder ligger i UT direkt efter den första flytten? Skriv dem uppifrån och ned.', ['A', 'B', 'C'],
                [step('Före flytten', 'IN har A, B och C nerifrån och upp. UT är tom.'),
                 step('Flytten', 'C flyttas först och hamnar längst ned i UT, sedan B och sist A överst. UT har A, B och '
                      'C uppifrån och ned.')],
                'Den översta noden i IN flyttas först och hamnar längst ned i UT.', niva='C', tn=3,
                kg='Skriv bokstäverna uppifrån och ned, åtskilda med kommatecken.'),
        ordning('I vilken ordning tas de fyra noderna ut?', ['A', 'B', 'C', 'D'],
                [step('Första uttaget', 'A ligger överst i UT och tas ut.'),
                 step('D läggs i IN', 'UT har fortfarande B och C, så B och sedan C tas ut därifrån.'),
                 step('Sista uttaget', 'UT är tom. D flyttas från IN till UT och tas ut.')],
                'Flytta bara när UT är tom. Var ligger D när B och C tas ut?', niva='C', tn=3),
        val('Vilken datastruktur beter sig programmet som, sett utifrån?', [
            alt('En FIFO-kö', True, 'Noderna tas ut i samma ordning som de lades in: A, B, C, D.'),
            alt('En stack', False, 'En stack skulle ge ut C först. Flytten vänder ordningen en gång till.'),
            alt('En prioritetskö', False, 'Noderna har inga värden. De tas ut i den ordning de lades in.'),
            alt('Ingen av dem', False, 'Noderna kommer ut i den ordning de lades in, precis som i en FIFO-kö.')],
            [step('Ordningen efter båda stackarna', 'Noderna lades in A, B, C, D och togs ut A, B, C, D.'),
             step('Två vändningar tar ut varandra', 'Varje stack vänder ordningen. Två vändningar ger tillbaka den ursprungliga ordningen, så '
                  'programmet fungerar som en FIFO-kö.')],
            'Jämför ordningen när noderna läggs in med ordningen när de tas ut. Vad gör varje stack med ordningen?',
            niva='A', tn=4, papper='Vilken datastruktur beter sig programmet som, sett utifrån? Motivera.'),
    ], 'Två stackar efter varandra vänder ordningen två gånger.', ['procedur', 'resonemang'], omr='ko_stack')


def u_mitt_i_sok():
    ut1, q = ko_kor(['C', 'D', 'E'], UT() + IN('F', 'G'))
    assert ut1 == ['C'] and q == ['D', 'E', 'F', 'G']
    ut2, s = stack_kor(['C', 'D', 'E'], UT() + IN('F', 'G') + UT())
    assert ut2 == ['E', 'G']
    intro = (p('<strong>BFS</strong>') + box_queue(['C', 'D', 'E'], 'FIFO-kö med C, D och E, där C står först.')
             + p('<strong>DFS</strong>') + box_stack(['C', 'D', 'E'], 'Stack med C, D och E nerifrån och upp.')
             + p('Bilderna visar kön mitt i en BFS och stacken mitt i en DFS. Nästa nod tas ut, och den har två grannar, '
                 'F och G, som inte är besökta. Grannarna läggs in i bokstavsordning.'))
    return uppgift('1.128', F_TEORI, intro, [
        val('Vilken nod tar BFS ut?', [
            alt('Noden C', True, 'C står först i kön och tas ut först.'),
            alt('Noden E', False, 'E står sist i kön. Den tas ut sist av de tre.'),
            alt('Noden F', False, 'F är inte inlagd än. Den läggs in när C tas ut.'),
            alt('Noden D', False, 'D står efter C i kön.')],
            [step('Först i kön', 'BFS tar ut den nod som står först, C.')],
            'BFS tar ut noden som har väntat längst.', tn=1),
        ordning('Hur ser BFS-kön ut när F och G har lagts in? Skriv noderna från den första i kön.',
                ['D', 'E', 'F', 'G'],
                [step('C tas ut', 'Kvar i kön: D och E.'),
                 step('F och G läggs sist', 'Kön blir D, E, F, G.')],
                'Grannarna läggs sist i kön, efter de noder som redan väntar.', tn=1,
                kg='Skriv bokstäverna från den första i kön, åtskilda med kommatecken.'),
        val('Vilken nod tar DFS ut efter den nod som har grannarna F och G?', [
            alt('Noden G', True, 'E tas ut först. Sedan läggs F och G in, och G hamnar överst.'),
            alt('Noden F', False, 'F läggs in före G och hamnar under G.'),
            alt('Noden D', False, 'D ligger under F och G och får vänta.'),
            alt('Noden C', False, 'C ligger längst ned i stacken.')],
            [step('Första uttaget', 'E ligger överst och tas ut.'),
             step('F och G läggs in', 'F och sedan G läggs överst. G ligger överst och tas ut härnäst.')],
            'Vilken nod lades in sist i stacken?', tn=2),
    ], 'BFS tar ut den nod som har väntat längst, och DFS tar ut den som lades in senast.', ['procedur', 'begrepp'],
        omr='ko_stack')


def u_kassako():
    tab = [(1, 3, 1), (2, 2, 2), (3, 0, 1), (4, 1, 2)]
    q, nr, betj, efter = deque(), 0, {}, {}
    for m, kom, serv in tab:
        for _ in range(kom):
            nr += 1
            q.append(nr)
        betj[m] = [q.popleft() for _ in range(serv)]
        efter[m] = len(q)
    assert efter[2] == 2 and betj[3] == [4] and betj[4] == [5, 6] and efter[4] == 0
    tabell = ('<table class="data"><thead><tr><th style="text-align:left">Minut</th>'
              '<th style="text-align:left">Nya</th><th style="text-align:left">Betjänade</th></tr>'
              '</thead><tbody>' + ''.join(f'<tr><td style="text-align:left">{m}</td><td style="text-align:left">{k}'
                                          f'</td><td style="text-align:left">{s}</td></tr>' for m, k, s in tab)
              + '</tbody></table>')
    intro = p('Kunderna vid en kassa står i en FIFO-kö. Tabellen visar hur många nya kunder som kommer och hur '
              'många som betjänas varje minut. Kön är tom från början. Kunderna får nummer 1, 2, 3 … i den ordning de kommer, och '
              'varje minut kommer de nya kunderna innan några betjänas.') + tabell
    return uppgift('1.129', F_STEG, intro, [
        tal('Hur många kunder står i kön efter minut 2?', 2,
            [step('Minut 1', 'Kund 1, 2 och 3 kommer. Kund 1 betjänas. Kvar: 2 och 3.'),
             step('Minut 2', 'Kund 4 och 5 kommer. Kund 2 och 3 betjänas. Kvar: 4 och 5, alltså 2 kunder.')],
            'Räkna minut för minut: lägg till de nya kunderna och dra bort de betjänade.', tn=1),
        tal('Vilket nummer har kunden som betjänas under minut 3?', 4,
            [step('Först i kön', 'Efter minut 2 står kund 4 först och kund 5 bakom.'),
             step('Minut 3', 'En kund betjänas, och det är den som står först: kund 4.')],
            'Vilken kund har väntat längst när minut 3 börjar?', tn=2),
        tal('Vilket nummer har den sista kunden som betjänas under minut 4?', 6,
            [step('Minut 4', 'Kund 6 kommer, så kön är 5, 6. Två kunder betjänas: först 5 och sedan 6.')],
            'Vilka står i kön under minut 4, och i vilken ordning betjänas de?', tn=2),
    ], 'I en FIFO-kö betjänas kunderna i den ordning de kom.', ['procedur'], omr='ko_stack')


def alla():
    U = [u_pannkakor(), u_tennisror(), u_telefonko(), u_vanda_ord(), u_parenteser(), u_webblasare(), u_budbil(),
         u_tva_stackar(), u_mitt_i_sok(), u_kassako()]
    ids = [u['id'] for u in U]
    assert ids == [f'1.{i}' for i in range(120, 130)], ids
    leds = [d['ledtrad'] for u in U for d in u['spelDelar']] + [u['ledtrad'] for u in U]
    assert len(leds) == len(set(leds)), 'samma ledtråd två gånger'
    return U


def main():
    skriv = '--skriv' in sys.argv
    src = open(BANK, encoding='utf-8', newline='').read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    nya = alla()
    nya_id = {u['id'] for u in nya}
    gamla_leds = {d.get('ledtrad') for u in bank if u['id'] not in nya_id for d in u.get('spelDelar') or []}
    assert not gamla_leds & {d['ledtrad'] for u in nya for d in u['spelDelar']}, 'ledtråd finns redan i banken'
    gamla = {u['id'] for u in bank if u['id'] in nya_id}
    bank = [u for u in bank if u['id'] not in nya_id] + nya
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    delkort = sum(len(u['spelDelar']) for u in nya)
    print(f'{len(nya)} uppgifter, {delkort} delkort ({len(gamla)} fanns redan). Ändrad: {ut != src}')
    if skriv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
