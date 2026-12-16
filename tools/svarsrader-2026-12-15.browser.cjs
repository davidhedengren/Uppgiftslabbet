'use strict';
/* Svarsrader på övningsblad (användarbeslut 2026-12-15).
   Kör: node tools/svarsrader-2026-12-15.browser.cjs
   Startar en egen statisk server för repot och kontrollerar svarsraderHTML och bladHTML
   i riktiga kurser. Se agent/SVARSRADER_2026-12-15.md. */
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');

const ROOT = path.join(__dirname, '..');
const TYP = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => {
  let u = decodeURIComponent(q.url.split('?')[0]);
  if (u.endsWith('/')) u += 'index.html';
  const p = path.join(ROOT, u);
  fs.readFile(p, (e, d) => {
    if (e) { r.writeHead(404); r.end(); return; }
    r.writeHead(200, { 'Content-Type': TYP[path.extname(p)] || 'application/octet-stream' });
    r.end(d);
  });
});

async function kurs(browser, port, id, fn, arg) {
  const page = await browser.newPage();
  await page.route('**/*', r => r.request().url().startsWith('http://127.0.0.1') ? r.continue() : r.abort());
  await page.goto(`http://127.0.0.1:${port}/?kurs=${id}`);
  await page.waitForFunction('typeof DB!=="undefined" && DB.bank.length>100', null, { timeout: 60000 });
  const svar = await page.evaluate(fn, arg);
  await page.close();
  return svar;
}

srv.listen(0, async () => {
  const port = srv.address().port;
  const browser = await chromium.launch({executablePath:process.env.CHROMIUM || undefined});
  try {
    /* Matematik 1: rätt antal svar, enheter och placering. */
    const ma1 = await kurs(browser, port, 'ma1', () => {
      const x = id => DB.bank.find(q => q.id === id);
      const tolka = id => {
        const d = document.createElement('div');
        d.innerHTML = svarsraderHTML(uppgiftsText(x(id)), x(id));
        return {
          svar: d.querySelectorAll('.svar').length,
          rad: d.querySelectorAll('.svarsrad-rad').length,
          skriv: d.querySelectorAll('.svarsrad-skriv').length,
          enheter: [...d.querySelectorAll('.svar-enhet')].map(e => e.textContent)
        };
      };
      const fel = [];
      let n = 0;
      for (const q of DB.bank) { try { svarsraderHTML(uppgiftsText(q), q); svarsraderHTML(uppgiftsText(q), q, true); n++; } catch (e) { fel.push(q.id); } }
      document.getElementById('svarsraderExport').checked = false;
      state.blad = ['0.02', '0.105'].map(x);
      const utan = bladHTML({ facit: false, typ: 'ovning' });
      document.getElementById('svarsraderExport').checked = true;
      const med = bladHTML({ facit: false, typ: 'ovning' });
      return {
        b002: tolka('0.02'), b0105: tolka('0.105'), b037: tolka('0.37'), b031: tolka('0.31'),
        b102: tolka('1.02'), b0197: tolka('0.197'), b2684: tolka('2.684'), b2673: tolka('2.673'), b2779: tolka('2.779'), b2767: tolka('2.767'), b2725: tolka('2.725'), b2797: tolka('2.797'), b2799: tolka('2.799'), b2803: tolka('2.803'), b2727: tolka('2.727'), fel, n,
        utan: /class="svar|svarsblad|pdf-namnfalt/.test(utan),
        med: [/svarsblad/.test(med), /pdf-namnfalt/.test(med), (med.match(/class="svar"/g) || []).length]
      };
    });
    assert.deepEqual(ma1.fel, [], 'svarsraderHTML ska klara alla Ma1-uppgifter');
    assert.ok(ma1.n > 5000);
    // 0.02: fyra korta deluppgifter, svaret på samma rad.
    assert.equal(ma1.b002.svar, 4); assert.equal(ma1.b002.rad, 4);
    // 0.105: tre långa delar, rutan under, enheter per del.
    assert.equal(ma1.b0105.svar, 3); assert.equal(ma1.b0105.rad, 0);
    assert.deepEqual(ma1.b0105.enheter, ['liter', 'km', '']);
    // 0.37: ”Förklara” ger skrivlinjer.
    assert.equal(ma1.b037.skriv, 2);
    // 0.31: ”Sätt ut … på tallinjen” ger ingen svarsrad.
    assert.equal(ma1.b031.svar + ma1.b031.skriv, 0);
    // 1.02: a), b), c) i stycken.
    assert.equal(ma1.b102.svar, 3);
    // 0.197: en fråga, en ruta med enheten kr.
    assert.equal(ma1.b0197.svar, 1); assert.deepEqual(ma1.b0197.enheter, ['kr']);
    // 2.684, 2.673: ”Vilken formel beskriver …” är ingen förklaringsfråga – ruta, inte skrivlinjer.
    for (const r of [ma1.b2684, ma1.b2673]) { assert.equal(r.svar, 1); assert.equal(r.skriv, 0); }
    // 2.779 ”Beskriv funktionen med en formel”: en svarslinje, inga skrivlinjer.
    assert.equal(ma1.b2779.svar, 1); assert.equal(ma1.b2779.skriv, 0);
    // 2.767 ”Fyll i värdetabellen”, 2.725 ”Gör klart värdetabellen”: eleven skriver i tabellen.
    for (const r of [ma1.b2767, ma1.b2725]) assert.equal(r.svar + r.skriv, 0);
    // ”Rita grafen” (2.797–2.804, c i 2.727): eleven ritar i rutnätet, bara avläsningarna får svarslinje.
    assert.equal(ma1.b2797.svar + ma1.b2797.skriv, 0);
    assert.equal(ma1.b2799.svar, 1); assert.deepEqual(ma1.b2799.enheter, ['liter']);
    assert.equal(ma1.b2803.svar, 2); assert.deepEqual(ma1.b2803.enheter, ['%', 'h']);
    assert.equal(ma1.b2727.svar + ma1.b2727.skriv, 2); // a) och b), inte c) Rita grafen
    // Utan valet: inget ändras i bladet.
    assert.equal(ma1.utan, false);
    assert.deepEqual(ma1.med, [true, true, 7]);

    const blad=await kurs(browser,port,'ma1',()=>{
      const klick=id=>document.getElementById(id).click();
      document.getElementById('bladTyp').value='ovning';
      document.getElementById('bDatum').value='2026-11-11';
      state.blad=['2.713','2.716','0.37'].map(id=>DB.bank.find(x=>x.id===id));
      layoutOppna();
      klick('lrRubrikNy');
      const namn='Funktioner <img src=x> & grafer';
      document.getElementById('lrRubrikText').value=namn;
      klick('lrRubrikSpara');
      const rot=document.getElementById('lrPapper');
      const h=rot.querySelector('h2.pdf-delrubrik');
      const rubrik=h.textContent===namn&&!h.querySelector('img');
      const rent=!rot.querySelector('[data-doc-field="date"],.pdf-ovningsmeta,.pdf-ovningsantal');
      if(!document.getElementById('lrSvar').checked) klick('lrSvar');
      const sparat=sparByggDokument('Test');
      state.blad=sparUppgifterUrDokument(sparat);
      const html=document.createElement('div');
      html.innerHTML=bladHTML({facit:true,typ:'ovning'});
      const antal=selector=>html.querySelectorAll(selector).length;
      const resultat={rubrik,rent,sparat:sparat.settings.answerLines,delar:antal('.pdf-delrubrik'),
        inline:antal('.svarsrad-rad'),skriv:antal('.svarsrad-skriv'),svar:antal('.svar'),
        nummer:[...html.querySelectorAll('.pn')].map(e=>e.textContent),
        original:DB.bank.some(q=>q._delrubrik)};
      const prov=bladHTML({facit:true,typ:'prov'});
      resultat.prov=prov.includes('pdf-provdatum')&&!prov.includes('pdf-delrubrik')&&prov.includes('november');
      rot.querySelector('.pdf-delrubrik').click();
      klick('lrRubrikTaBort');
      resultat.borta=!rot.querySelector('.pdf-delrubrik')&&state.blad.length===3;
      return resultat;
    });
    assert.deepEqual(blad,{rubrik:true,rent:true,sparat:true,delar:2,inline:2,skriv:2,svar:2,
      nummer:['1.','2.','3.'],original:false,prov:true,borta:true});

    /* Fysik 1: delar i <ol>, där bokstäverna kommer från stilmallen. */
    const fy1 = await kurs(browser, port, 'fysik1', () => {
      const x = id => DB.bank.find(q => q.id === id);
      const d = document.createElement('div');
      d.innerHTML = svarsraderHTML(uppgiftsText(x('2.2')), x('2.2'));
      const e = document.createElement('div');
      e.innerHTML = svarsraderHTML(uppgiftsText(x('3.4')), x('3.4'));
      return {
        li22: [...d.querySelectorAll('ol > li')].map(li => li.querySelectorAll('.svar').length),
        enh22: [...d.querySelectorAll('.svar-enhet')].map(s => s.textContent),
        li34: [...e.querySelectorAll('ol > li')].map(li => li.querySelectorAll('.svar,.svarsrad-forsta').length)
      };
    });
    assert.deepEqual(fy1.li22, [1, 1]);
    assert.deepEqual(fy1.enh22, ['g/cm³', 'g']);
    assert.deepEqual(fy1.li34, [1, 1, 1, 1]);
    console.log('svarsrader: ok');
  } finally {
    await browser.close();
    srv.close();
  }
});
