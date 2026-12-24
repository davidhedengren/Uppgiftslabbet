'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const src = fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8');
const bank = JSON.parse(src.slice(src.indexOf('['), src.lastIndexOf(']') + 1));
const kap = bank.filter(t => t.kap === 4 && !/^newton[123]$/.test(t.omr));
const q = n => kap.find(t => t.id === '4.' + n);
const del = (n, l) => q(n).spelDelar.find(d => d.etikett === l);
const text = s => s.replace(/<svg\b[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').replace(/\s+/g,' ').trim();
const near = (a,b) => assert.ok(Math.abs(a-b) < 1e-5, a+' ≠ '+b);
function krafter(s) {
  return Array.from(s.matchAll(/<g data-force-origin="([^"]+)" data-force-vector="([^"]+)"><line x1="([^"]+)" y1="([^"]+)"/g), m => {
    const p = m[1].split(',').map(Number);
    assert.deepEqual(p,[+m[3],+m[4]]);
    return [...p,...m[2].split(',').map(Number)];
  });
}
const moment = (f, cx, cy) => f.reduce((sum,[x,y,u,v]) => sum+(x-cx)*v-(y-cy)*u,0);

test('Kapitlet omfattar också kraftvektorer med äldre nummer. Frågor och facit har samma indelning', () => {
  assert.ok(kap.length >= 993);
  assert.ok(kap.filter(t => t.id.startsWith('3.') && t.omr === 'kraftvektorer').length >= 107);
  for (const t of kap) {
    const count = (t.t.match(/<li>/g)||[]).length;
    assert.equal(count,(t.s.match(/class="facit-del"/g)||[]).length,t.id);
    assert.doesNotMatch(t.t,/<ol>|<p>(?:<strong>)?a\)/,t.id);
    if (!t.spelDelar) continue;
    assert.equal(count,t.spelDelar.length,t.id);
    const intro = text(t.spelIntro);
    // tom inledning är tillåten när varje delfråga själv innehåller allt som behövs
    assert.ok(intro||t.spelDelar.every(d=>text(d.fraga).length>60),t.id);
    for (const d of t.spelDelar) {
      const id = t.id + d.etikett;
      const full = d.t || t.spelIntro + '<p>'+d.fraga+'</p>';
      assert.ok(full.startsWith(t.spelIntro),id);
      assert.ok(!intro||!text(full.slice(t.spelIntro.length)).includes(intro),id);
      assert.ok((full.match(/<svg\b/g)||[]).length <= 1,id);
      assert.doesNotMatch(text(d.fraga),/^[a-zåäö]/,id);
    }
  }
});
test('En enda inledning, med de tidigare resultaten bara på kort som behöver dem', () => {
  for (const n of [11,45,51,57,61,63,151,158,167,220,225,249,304]) {
    assert.match(text(del(n,'a').fraga),/^(Bestäm|Hur|Vilken)/,String(n));
  }
  for(const [n,l,p] of [[11,'b',/491 N/],[57,'b',/13,75 kN/],[151,'b',/12 N/],
    [220,'b',/49,1 N/],[225,'c',/48 m\/s²/],[912,'c',/3,93 m\/s²/]]) {
    assert.match(text(del(n,l).t),p);
    assert.doesNotMatch(text(q(n).t),p);
  }
  for(const n of [132,144,199,222,263]) {
    assert.doesNotMatch(text(q(n).t.split('<ol')[0]),/Rita/);
    assert.match(q(n).t,/<li>Rita/);
  }
});
test('Nytt försök visar rätt figur och givna värden', () => {
  for(const [n,l,wanted,other] of [
    [44,'b',/horisontellt/,/uppåt|<svg/],[98,'c',/drar rakt uppåt/,/nedåt|<svg/],
    [51,'d',/0,80 m/,/0,50 m/],[130,'d',/lika/,/1,5 m/],
    [207,'c',/25 N\/m/,/257 g|<svg/],[245,'c',/>0,10 m</,/0,20 m/],
    [251,'b',/>m = \?</,/2800 kg/],[545,'c',/under horisontalplanet/,/över horisontalplanet/]
  ]) {
    assert.match(del(n,l).t,wanted);
    assert.doesNotMatch(del(n,l).t,other);
  }
  assert.match(del(245,'b').t,/>0,20 m</);
  assert.match(del(251,'a').t,/>2800 kg</);
  assert.match(del(251,'a').t,/>x</);
});
test('Staplade föremål, tryck på låda och stege har både kraft- och momentjämvikt', () => {
  for(const [n,s] of [[1,q(1).s],[98,q(98).t],[133,q(133).s],[263,q(263).s]]) {
    const f = krafter(s);
    assert.equal(f.length,n===263 ? 4 : 3);
    near(f.reduce((r,k)=>r+k[2],0),0);
    near(f.reduce((r,k)=>r+k[3],0),0);
    near(moment(f,0,0),0);
    if(n!==263)assert.equal(new Set(f.map(k=>k[0])).size,3);
  }
});
test('Vid glidning ligger friktion och normalkraft i kontaktytan', () => {
  const rad = 25*Math.PI/180;
  const [g,n,f] = krafter(q(911).s);
  assert.deepEqual(g.slice(0,2),[227.7,103.7]);
  for (const [x,y] of [n,f]) near((x-g[0])*Math.sin(rad)+(y-g[1])*Math.cos(rad),17);
  near(n[2]*Math.cos(rad)-n[3]*Math.sin(rad),0);
  near(f[2]*Math.sin(rad)+f[3]*Math.cos(rad),0);
  near(Math.hypot(f[2],f[3])/Math.hypot(n[2],n[3]),0.30);
  near(moment([g,n,f],g[0],g[1]),0);
  const last = krafter(del(912,'b').s);
  assert.deepEqual(last.map(k=>k[1]),[119,151,151]);
  near(last[0][3],-last[1][3]);
  near(-last[2][2]/last[0][3],0.40);
  near(moment(last,160,119),0);
});
test('Tryck på vagn, låda och boll börjar vid kontakten, tyngdkraft i centrum', () => {
  for(const [id,x] of [[913,[168,310]],[918,[169,311,240]],[922,[198,282]],[923,[174,198,206]]]) {
    assert.deepEqual(Array.from(q(id).t.matchAll(/<g class="kraftpil"><path d="M(\d+) /g),m=>+m[1]),x);
  }
  assert.match(q(918).t,/Bea trycker emot/);
  const [wire,weight] = krafter(q(1459).t);
  assert.deepEqual(weight.slice(0,2),[200,170]);
  near(-wire[3]/weight[3],(9.82+0.50)/9.82);
  const [thrust,gravity] = krafter(q(1460).t);
  assert.deepEqual(thrust.slice(0,2),[200,170]);
  assert.deepEqual(gravity.slice(0,2),[200,110]);
  near(-gravity[3]/thrust[3],0.50*9.82/12);
});
