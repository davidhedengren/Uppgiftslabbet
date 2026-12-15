'use strict';
// Ma1 Koordinatsystem, formel, värdetabell och graf (representationer), 2026-12-15:
// räta linjens ekvation flyttad till rätt område, 32 nya kort på nivå 1–2 och inga streckade linjer.
// Skript: tools/ma1-representationer-urval-2026-12-15.py, logg: agent/MA1_REPRESENTATIONER_URVAL_2026-12-15.md
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const context = {window:{}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../uppgifterma1.js'),'utf8'),context);
const bank = JSON.parse(JSON.stringify(context.window.BANKMA1));
const byId = new Map(bank.map(t=>[t.id,t]));
const nya = Array.from({length:32},(_,i)=>byId.get('2.'+(765+i)));
const BLF='bestamma_linjar_funktion', LF='linjara_funktioner', RLE='rata_linjens_ekvation';
const FLYTT = {
  '2.665':BLF,'2.673':BLF,'2.678':BLF,'2.684':BLF,'2.687':BLF,'2.737':BLF,'2.742':BLF,'2.748':BLF,'2.756':BLF,
  '2.757':BLF,'2.760':BLF,'2.762':BLF,'2.753':BLF,'2.549':BLF,'2.708':BLF,'2.744':BLF,'2.743':BLF,'2.751':BLF,
  '2.758':BLF,'2.755':BLF,'2.763':BLF,'2.70':BLF,'2.761':BLF,'2.746':BLF,'2.733':LF,'2.754':LF,'2.764':LF,
  '2.759':LF,'2.336':BLF,'2.66':BLF,'2.68':BLF,'2.240':BLF,'2.338':BLF,'2.444':BLF,'2.332':BLF,'2.333':BLF,
  '2.17':RLE,'2.447':RLE,
};
const synlig = h => String(h||'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ');
const rep = bank.filter(t=>t.omr==='representationer');

test('Uppgifter där eleven bestämmer linjens formel ligger i rätt område',()=>{
  for(const [id,omr] of Object.entries(FLYTT)){
    const t=byId.get(id);
    assert.equal(t.omr,omr,id);
    assert.ok(!('omrTidigare' in t),id+': inget omrTidigare, annars lyfter KG elevens värde till det nya området');
  }
  // Räta linjens ekvation finns bara i 1b/1c
  for(const id of ['2.17','2.447'])assert.deepEqual(byId.get(id).kurs,['1b','1c']);
  // Inga uppgifter kvar i området som ber eleven bestämma lutning eller formel ur en tabell
  for(const t of rep){
    assert.doesNotMatch(synlig(t.t),/parallell|Bestäm \\\(k\\\)|Bestäm \\\(b\\\)|Bestäm funktionsuttrycket|Bestäm ett funktionsuttryck/,t.id);
  }
});

test('32 nya kort på nivå 1–2 för hela Ma1, med facitmall och ledtråd',()=>{
  const familjer=new Set(rep.map(t=>t.familj));
  for(const t of nya){
    assert.ok(t,'saknas');
    assert.equal(t.omr,'representationer');
    assert.deepEqual(t.kurs,['1a','1b','1c']);
    assert.ok([1,2].includes(t.traningsniva),t.id);
    assert.ok(familjer.has(t.familj),t.id+' familj');
    assert.equal(t.spel,true); assert.equal(t.självrättning,true);
    assert.equal(t.miniräknare,false); assert.equal(t.geogebra,false);
    assert.match(t.s,/facit-v2 facit-stegvis/); assert.match(t.s,/facit-rubrik/); assert.match(t.s,/facit-svar/);
    assert.ok(t.ledtrad && t.ledtrad.length>20,t.id+' ledtråd');
    assert.doesNotMatch(t.t+t.s,/<p><\/p>/);
    assert.doesNotMatch(synlig(t.t),/Svara|Avrunda|GeoGebra|Ange \\\(/,t.id);
    if(t.alternativ){
      assert.equal(t.alternativ.filter(a=>a.ratt).length,1,t.id);
      for(const a of t.alternativ)if(!a.ratt)assert.ok(a.kommentar,t.id);
    }
    for(const d of t.spelDelar||[]){
      assert.ok(d.t.startsWith(t.spelIntro),t.id+d.etikett);
      assert.ok(d.ledtrad && d.s.includes('facit-svar'),t.id+d.etikett);
      assert.ok([1,2].includes(d.traningsniva));
    }
    if(Array.isArray(t.rättSvar) && t.spelDelar)assert.equal(t.rättSvar.length,t.spelDelar.length,t.id);
  }
  const kort=nya.flatMap(t=>t.spelDelar&&t.spelDelar.length>1?t.spelDelar:[t]);
  assert.equal(kort.length,37); // 28 hela kort och 9 delkort
  // Ma1a har minst 100 kort på nivå 1–2 i området
  const ma1a=rep.filter(t=>t.kurs.includes('1a')).flatMap(t=>t.spelDelning==='deluppgifter'&&(t.spelDelar||[]).length>1?t.spelDelar.map(d=>d.traningsniva??t.traningsniva):[t.traningsniva]);
  assert.ok(ma1a.filter(n=>n<=2).length>=100);
});

test('De nya korten har rätt svar (räknat oberoende av facit)',()=>{
  const a=n=>byId.get('2.'+n).rättSvar;
  assert.equal(a(765),25*3); assert.equal(a(766),2*-3-7); assert.deepEqual(a(767),[-2,0,3].map(x=>x+4));
  assert.equal(a(768),9); assert.equal(a(769),(2350-350)/500);
  assert.deepEqual(a(770),[6*0-2,(16+2)/6,6*5-2]); assert.deepEqual(a(771),[1.5*2+2,1.5*6+2,(14-2)/1.5]);
  assert.equal(a(773),2*4+2); assert.equal(a(774),6-2); assert.deepEqual(a(775),[-4,4/2]);
  assert.deepEqual(a(776),[-2*-1+1,1,1,-2*2+1]); assert.deepEqual(a(777),[2**2-1,-2]);
  assert.deepEqual(a(778),[50,(120-50)/10]);
  assert.equal(a(779),'4*x'); assert.equal(a(780),'x-7'); assert.equal(a(781),'110*x');
  assert.equal(a(782),'500+75*x'); assert.equal(a(783),'60-8*x');
  assert.equal(a(791),6); assert.equal(a(792),4); assert.equal(a(793),8); assert.equal(12-8,8-0.5*8);
  assert.equal(a(794),'(2,6)'); assert.equal(2+4,3*2); assert.equal(a(795),4.5); assert.deepEqual(a(796),['15*x',45,4]);
  const ratt=n=>byId.get('2.'+n).alternativ.find(o=>o.ratt).txt;
  assert.equal(ratt(772),'\\((2,5)\\)'); assert.equal(ratt(784),'\\(y=5x\\)'); assert.equal(ratt(785),'\\(y=10-x\\)');
  assert.equal(ratt(786),'\\(y=2x-1\\)'); assert.equal(ratt(787),'\\(y=14x+4\\)'); assert.equal(ratt(788),'\\(y=2x\\)');
  assert.equal(ratt(789),'\\(y=4-2x\\)'); assert.equal(ratt(790),'Graf A');
  for(const [x,y] of [[1,1],[2,3],[4,7]])assert.equal(2*x-1,y);
  for(const [x,y] of [[1,18],[2,32],[3,46]])assert.equal(14*x+4,y);
});

test('Inga streckade linjer i områdets grafer, och texten talar om färger',()=>{
  const delar=t=>[t.t,t.s,t.spelIntro,...(t.spelDelar||[]).flatMap(d=>[d.t,d.s])].join('');
  for(const t of rep.concat(Object.keys(FLYTT).map(id=>byId.get(id)))){
    assert.doesNotMatch(delar(t),/stroke-dasharray/,t.id);
    assert.doesNotMatch(delar(t),/streckad|heldragn/,t.id);
  }
  assert.match(byId.get('2.705').t,/den röda grafens .* den blå grafens/);
  // 6.10–6.82: den andra linjen är röd i stället för mörkblå och streckad
  for(const id of ['6.10','6.11','6.77','6.78','6.79','6.81','6.82']){
    assert.doesNotMatch(byId.get(id).t,/#315f91/); assert.match(byId.get(id).t,/#b2371a/);
  }
});
