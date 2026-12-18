'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const ctx={window:{}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'..','uppgifterma1.js'),'utf8'),ctx);
const bank=JSON.parse(JSON.stringify(ctx.window.BANKMA1));
const ids='2.29 2.31 2.70 2.93 2.106 2.107 2.110 2.113 2.115 2.132 2.148 2.153 2.243 2.254 2.384 2.386 2.387 2.388 2.390 2.409 2.433 2.437 2.440 2.441 2.442 6.56 6.87 6.91 6.140'.split(' ');
const q=id=>bank.find(x=>x.id===id);
const svar=id=>q(id).rättSvar;
const valda=ids.map(q);
const notation=/kostnadsfunktion|vinstfunktion|(?<![a-zåäö])[a-z]\s*(?:\\+left)?\s*\(\s*[-−+a-z0-9]/i;

test('Alla tre spår får samma uppgifter med x och y i fråga, delkort, facit och svar',()=>{
  assert.equal(valda.length,29);
  assert.equal(valda.flatMap(t=>t.spelDelar||[t]).length,46);
  for(const t of valda){
    assert.deepEqual(t.kurs,['1a','1b','1c'],t.id);
    assert.ok(t.spel);
    assert.doesNotMatch(JSON.stringify(t),notation,t.id);
    for(const d of t.spelDelar||[t]){
      if(d!==t){
        assert.ok(d.t.startsWith(t.spelIntro)&&t.s.includes(d.s),t.id);
        assert.ok(t.t.includes(d.etikett+') '),t.id);
      }
      assert.equal((d.s.match(/class="facit-svar"/g)||[]).length,1,t.id);
      assert.ok(d.ledtrad&&d.s.includes('facit-rubrik'),t.id);
      assert.equal(d.geogebra??t.geogebra,false);
      const utanRäknare=['2.386','2.387','2.388','2.390'].includes(t.id)||(t.id==='2.93'&&d.etikett==='b');
      assert.equal(d.miniräknare??t.miniräknare,!utanRäknare,t.id);
    }
  }
  for(const t of bank.filter(t=>t.kurs.includes('1a')&&['linjara_funktioner','bestamma_linjar_funktion'].includes(t.omr))){
    assert.doesNotMatch(JSON.stringify([t.t,t.s,t.ledtrad,t.spelDelar,t.alternativ,t.rättSvar]),notation,t.id);
  }
});

test('Beräkna pris, tid, fast avgift, vinst och jämförelser',()=>{
  assert.deepEqual(svar('2.29'),['y=620*x+1800',(9240-1800)/620,null]);
  assert.match(q('2.31').s,/2\{,\}80\(x-120\)/);
  assert.deepEqual(svar('2.93'),[59+12*8,null]);
  assert.equal(svar('2.110'),650);
  assert.deepEqual(svar('2.113'),[60*80-2400,'y=60*x-2400',Math.floor(2400/60)+1]);
  const pris=(970-610)/(10-4),fast=610-4*pris;
  assert.equal(svar('2.132'),'x>'+(fast-250)/(75-pris));
  assert.deepEqual(svar('2.153'),[(199-99)*100/(200-120),'A']);
  assert.equal(svar('2.254')[0],'y=16*x+55');
  assert.equal(svar('2.437'),90);
  assert.deepEqual(svar('2.441'),['y=480*x+600',Math.floor((4000-600)/480)]);
  assert.equal(svar('6.87'),'y=14*x+75');
  assert.equal(svar('6.91'),'y=129+0.60*x');
  assert.deepEqual(svar('6.140'),[(189-129)*100/(80-30),'A','B']);
  for(const d of [q('2.106'),q('2.254').spelDelar[1],q('2.409'),q('6.56')]){
    assert.equal(d.alternativ.filter(a=>a.ratt).length,1);
    assert.ok(d.alternativ.every(a=>a.ratt||a.kommentar));
  }
  assert.equal(q('2.106').alternativ.find(a=>a.ratt).txt,'\\(y=5x-2\\)');
});

test('Linjer, vattenmängder och tider följer samma samband',()=>{
  const takt=(600-320)/(4+6/2);
  assert.deepEqual(svar('2.70'),[takt,['y=600-40*x','y=520-20*x'],[600,600-4*takt,320]]);
  assert.deepEqual(svar('2.107'),['y=4.4-0.1*x',6+(38-25)]);
  assert.deepEqual(svar('2.115'),['y=96-6*x',96/2/6]);
  assert.equal(svar('2.243'),'y=900-55*x');
  assert.equal(svar('2.384'),(5+17)/2);
  assert.equal(svar('2.386'),(10-4)/3);
  assert.equal(svar('2.387'),1+3*2);
  assert.equal(svar('2.388'),(18+2)/5);
  assert.equal(svar('2.390'),17-4-2*4);
  assert.equal(svar('2.433'),-5+(-5-2));
  assert.equal(svar('2.440'),300);
  assert.match(q('2.442').s,/49,4/);
});
