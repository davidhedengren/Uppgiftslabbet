'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

function bank(suffix) {
  const c = {window: {}};
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgifter'+suffix+'.js'), 'utf8'), c);
  return new Map(c.window['BANK'+suffix].map(t=>[t.id,t]));
}
const fy1=bank(''), fy2=bank('2');
const clean=s=>s.replace(/<svg\b[\s\S]*?<\/svg>/g,'').replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim();
const drawings=s=>(s.match(/<svg\b/g)||[]).length;
const part=(bank,id,j)=>bank.get(id).spelDelar[j];
const forces=s=>Array.from(s.matchAll(/data-force-origin="([^"]+)" data-force-vector="([^"]+)"/g),m=>[...m[1].split(','),...m[2].split(',')].map(Number));

test('Ett gemensamt underlag, sedan bara frågan och eventuella nya data',()=>{
  for (const [bank,ids] of [[fy1,['2.5','3.43','3.73','3.82','3.93','3.311','5.53','5.145','5.386','6.72','7.16','8.126','8.127','9.47','9.84']],
                            [fy2,['2.54','2.179','2.334','3.48','3.104','5.16','5.19','5.20','5.25','5.42','5.361','6.55']]]) {
    for(const id of ids) {
      const t=bank.get(id);
      assert.ok(clean(t.spelIntro),id);
      assert.match(t.t,/<ol type="a"/,id);
      assert.equal(t.t.match(/<li>/g).length,t.spelDelar.length,id);
      for(const d of t.spelDelar) {
        const tag=id+d.etikett;
        assert.ok(d.t.startsWith(t.spelIntro),tag);
        const tail=clean(d.t.slice(t.spelIntro.length));
        assert.equal(tail,clean(d.fraga),tag);
        assert.ok(tail && !tail.includes(clean(t.spelIntro)),tag);
        assert.ok(drawings(d.t)<=1,tag);
      }
    }
  }
  assert.equal(part(fy1,'5.53',0).fraga,'Hur mycket ökar vagnens lägesenergi?');
  assert.match(part(fy1,'3.311',2).fraga,/50 s/);
  assert.match(part(fy1,'8.127',2).fraga,/45 Ω/);
  assert.match(part(fy1,'9.61',2).fraga,/0,042132 u/);
  assert.match(part(fy2,'3.104',2).fraga,/kopplas bort.*fördubblas/);
  assert.match(part(fy2,'6.55',1).fraga,/7,2 [µμ]s/);
  assert.match(part(fy2,'5.361',1).fraga,/1 040/);
});

test('Delarna i samma serie kan skiljas åt även utan svarsfältet',()=>{
  for(const [course,bank] of [['Fy1',fy1],['Fy2',fy2]]) for(const t of bank.values()) {
    if(!t.spelDelar) continue;
    const cards=t.spelDelar.filter(d=>d.spel!==false).map(d=>d.t||((t.spelIntro||'')+d.fraga));
    assert.equal(new Set(cards).size,cards.length,course+' '+t.id);
  }
  for(const [id,names,units] of [
    ['5.16',['2,0°','bågminuter','bågsekunder'],['m','km','km']],
    ['5.19',['meter','ljusår'],['m','ljusår']],
    ['5.20',['parsec','meter'],['pc','m']],
    ['5.25',['parsec','bågsekunder'],['pc','″']]
  ]) {
    const t=fy2.get(id);
    assert.deepEqual([...t.svarEnhet],units);
    t.spelDelar.forEach((d,j)=>assert.ok(d.fraga.includes(names[j]),id+d.etikett));
    assert.equal(new Set(t.spelDelar.map(d=>d.ledtrad)).size,names.length);
  }
  assert.ok(Math.abs(fy2.get('5.20').rättSvar[0]-1/0.393)<1e-10);
  assert.ok(Math.abs(fy2.get('5.19').rättSvar[0]/(62000*3.086e16)-1)<0.001);
});

test('Två hela kopplingar i samma bild och rätt underlag till varje del',()=>{
  for(const d of fy1.get('8.126').spelDelar) {
    assert.match(d.t,/>Krets A<\/text>.*>Krets B<\/text>/s);
    assert.equal((d.t.match(/<ellipse\b[^>]*rx="14"/g)||[]).length,6);
    assert.doesNotMatch(d.fraga,/class="fig/);
  }
  assert.deepEqual(Array.from(fy1.get('3.82').spelDelar,d=>drawings(d.t)),[0,1,1]);
  assert.deepEqual(Array.from(fy2.get('5.42').spelDelar,d=>drawings(d.t)),[1,0,0,0,0,0]);
  assert.doesNotMatch(fy1.get('3.311').t,/Pilarna visar riktningarna/);
  assert.doesNotMatch(fy1.get('8.621').t,/>\?<\/text>/);
  assert.match(fy2.get('3.95').t,/>N<\/text>/);
});

test('Kraftpilar utgår från kroppen, kontakten eller tyngdpunkten',()=>{
  for (const id of ['6.315','6.316','6.319','6.324','6.329','6.361']) {
    const s=fy1.get(id).t;
    const [,cx,cy,r]=s.match(/<ellipse cx="(\d+)" cy="(\d+)" rx="(\d+)"/).map(Number);
    const v=forces(s);
    assert.ok(v.some(([x,y,u,w])=>x===cx&&y===cy&&u===0&&w<0),id);
    assert.ok(v.some(([x,y,u,w])=>x===cx&&y===cy&&u===0&&w>0),id);
    if(['6.316','6.324','6.329'].includes(id))
      assert.ok(v.some(([x,y,u,w])=>x===cx&&y===cy-r&&u===0&&(id==='6.329'?w>0:w<0)),id);
  }
  assert.deepEqual(forces(fy1.get('9.763').t),[[184,101,0,-93],[184,229,0,79]]);
  assert.deepEqual(forces(fy1.get('5.386').s),[[164,166,0,-146],[164,125,0,86]]);
  for(const id of ['6.550','6.554','6.555'])assert.deepEqual(forces(fy1.get(id).t),[[200,105,0,72]]);
  const [a,b]=forces(fy1.get('8.903').t);
  assert.deepEqual(a.slice(0,2),b.slice(0,2));
  assert.equal(a[2],-3*b[2]);
  const [[x,y,u,v]]=forces(fy2.get('1.33').t);
  const theta=18*Math.PI/180;
  assert.ok(Math.abs(x-30-120*Math.cos(theta))<0.01 && Math.abs(y-150+120*Math.sin(theta))<0.01);
  assert.ok(Math.abs(u*Math.cos(theta)-v*Math.sin(theta))<0.01);
  assert.match(fy2.get('3.422').t,/x1="274" y1="125.0"/);
});

test('Ett val i träningen och en motivering på övningsbladet',()=>{
  const t=fy1.get('8.126');
  assert.equal((t.t.match(/Motivera/g)||[]).length,2);
  for(const d of [...t.spelDelar,part(fy1,'8.98',3),part(fy1,'9.56',1),fy2.get('3.200')]){
    assert.ok(d.alternativ.length>=2);
    assert.doesNotMatch(clean(d.t),/Motivera|Förklara varför/);
  }
});
