'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const ctx={window:{}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'..','uppgifterma1.js'),'utf8'),ctx);
const bank=JSON.parse(JSON.stringify(ctx.window.BANKMA1));
const qs=Array.from({length:56},(_,i)=>bank.find(t=>t.id==='2.'+(823+i)));
const get=n=>qs[n-823];
const svar=n=>get(n).rättSvar;
const cards=qs.flatMap(q=>q.spelDelar||[q]);

test('Linjära funktioner i 1a har 56 nya E-uppgifter och 96 fristående kort',()=>{
  assert.equal(new Set(bank.map(q=>q.id)).size,bank.length);
  assert.equal(cards.length,96);
  assert.equal(cards.filter(q=>q.traningsniva===1).length,52);
  assert.equal(cards.filter(q=>q.traningsniva===2).length,44);
  for(const q of qs){
    assert.equal(q.omr,'linjara_funktioner');
    assert.deepEqual(q.kurs,['1a']);
    assert.ok(q.spel && q.självrättning);
    assert.doesNotMatch(JSON.stringify(q),/riktningskoefficient|funktionsvärde|funktionsuttryck|undefined|NaN/i);
    assert.equal(q.miniräknare,q.id==='2.877');
    if(q.spelDelar){
      assert.equal(q.spelDelning,'deluppgifter');
      assert.deepEqual(q.spelDelar.map(d=>d.etikett),['a','b','c']);
      assert.deepEqual(q.spelDelar.map(d=>d.rättSvar),svar(Number(q.id.slice(2))));
      assert.deepEqual(q.spelDelar.map(d=>d.svarFormat),q.svarFormat);
      assert.equal((q.s.match(/class="facit-del"/g)||[]).length,3);
      q.spelDelar.forEach((d,i)=>{
        assert.ok(d.t.startsWith(q.spelIntro)&&q.t.includes(d.etikett+') ')&&q.s.includes(d.s),q.id);
        assert.equal(d.svarEnhet??null,q.svarEnhet?.[i]??null);
        assert.equal(d.miniräknare,q.id==='2.877'&&i===2);
      });
    }
  }
  for(const d of cards){
    assert.equal(d.niva,'E');
    assert.equal(d.geogebra,false);
    assert.ok(d.ledtrad.length>15);
    assert.match(d.s,/class="facit-rubrik"/);
    assert.equal((d.s.match(/class="facit-svar"/g)||[]).length,1);
  }
});

test('k och m har egna ordnade fält, även när ett värde är noll eller underförstått',()=>{
  const par=[[2,3],[5,1],[3,-4],[-2,6],[-4,-1],[1,7],[-1,4],[6,0],[0,3],[2,9],[-3,8],[.5,-3]];
  par.forEach((p,i)=>assert.deepEqual(svar(823+i),p));
  for(let n=823;n<=842;n++){
    assert.deepEqual(get(n).svarEtiketter,['k','m']);
    assert.equal(get(n).svarsstruktur,'ordnad');
    assert.deepEqual(get(n).svarFormat,['numeriskt','numeriskt']);
  }
  assert.match(get(833).t,/8-3x/);
});

test('Beräkna k och m ur de ritade punkterna och jämför med hela linjen',()=>{
  for(const n of [835,836,837,838,839,840,841,842,847,848,863,864,865,866]){
    const html=get(n).t;
    const points=Array.from(html.matchAll(/<circle cx="([\d.]+)" cy="([\d.]+)"/g),
      ([,x,y])=>[(x-160)/29,(160-y)/29]);
    assert.equal(points.length,2);
    const [[a,b],[c,d]]=points;
    const k=(d-b)/(c-a),m=b-a*k;
    const ends=html.match(/<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#1555b5"/);
    for(const i of [1,3])assert.ok(Math.abs((160-ends[i+1])/29-k*(ends[i]-160)/29-m)<.00001,n.toString());
    if(n<=842)assert.deepEqual(svar(n),[k,m]);
    else if(n<=848)assert.deepEqual(svar(n),[m,k,k*(n===847?-2:2)+m]);
    else assert.equal(svar(n),({863:4*k+m,864:m-k,865:k,866:m})[n]);
    assert.match(html,/aria-label="Rät linje/);
  }
});

test('Linjer, insättningar och tabeller, även x-steg på två',()=>{
  const facit=[[3,2,3*2+2],[4,-2,4*3-2],[-2,5,-2*4+5],[-1,6,6-(-2)],
    [4,-5,1],[8,-7,0],[7,-1,-2],[6,-4,-8],[2+5,3*2-1,-4*2+7],[-1+4,2*(-1)-5,-3*(-1)-2]];
  facit.forEach((a,i)=>assert.deepEqual(svar(i<4?843+i:845+i),a));
  for(let n=855;n<=858;n++){
    const [a,b,c,u,v,w]=Array.from(get(n).t.matchAll(/<td>([^<]+)<\/td>/g),r=>Number(r[1].replace('−','-')));
    const k=(w-u)/(c-a),m=u-k*a;
    assert.equal(v,k*b+m);
    assert.deepEqual(svar(n),[m,k,k*(2*c-b)+m]);
  }
  assert.deepEqual([859,860,861,862].map(svar),[2*3+5,5*2-3,10-3*4,4*(-2)+1]);
});

test('Fast avgift, pris per enhet, hela priset och fakturans antal timmar',()=>{
  for(const [n,k,m] of [[867,450,300],[868,80,50],[869,20,90],[870,12,40]]){
    assert.equal(svar(n),'y='+k+'*x+'+m);
    assert.equal(get(n).svarFormat,'uttryck');
  }
  assert.deepEqual([871,872,873,874].map(svar),[520,150,35,65]);
  assert.deepEqual(svar(875),[400,200+3*400,'y=400*x+200']);
  assert.deepEqual(svar(876),[350,600,350+2*600]);
  assert.deepEqual(svar(877),[75+45,'y=45*x+75',75+6*45]);
  assert.deepEqual(svar(878),[500,300+4*500,(1800-300)/500]);
  assert.deepEqual(get(878).svarEnhet,['kr','kr','h']);
});
