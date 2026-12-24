// Kvalitetslyftet omgång 53: riktningsfrågor och serier av kort som alltid hade samma sorts svar.
const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');
const UL=path.join(__dirname,'..');
const bank=f=>{const w={};new Function('window',fs.readFileSync(path.join(UL,f),'utf8'))(w);return new Map(Object.values(w)[0].map(q=>[q.id,q]))};
const F1=bank('uppgifter.js'),F2=bank('uppgifter2.js'),M1=bank('uppgifterma1.js'),C=bank('uppgiftermato1.js'),D=bank('uppgiftermato2.js');
const ratt=q=>{const r=q.alternativ.filter(a=>a.ratt);assert.equal(r.length,1,q.id);return r[0].txt};
const kors=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const namn={'1,0,0':'åt höger','-1,0,0':'åt vänster','0,1,0':'uppåt','0,-1,0':'nedåt','0,0,1':'ut ur pappret','0,0,-1':'in i pappret'};
const vek=s=>Object.keys(namn).find(k=>namn[k]===s).split(',').map(Number);
const INUT={in:[0,0,-1],ut:[0,0,1]},POS={ovanför:[0,1,0],under:[0,-1,0],'till höger om':[1,0,0],'till vänster om':[-1,0,0]};
const falt=(strom,pos)=>namn[kors(strom,pos).map(x=>x+0).join(',')];   // B ∝ I × r
test('strömmens riktning följer av fältet i P',()=>{for(const id of ['3.153','3.156','3.159']){const q=F2.get(id);
  const [,var_,at]=q.t.match(/P ligger (ovanför|under|till höger om|till vänster om) ledaren\. Där pekar magnetfältet (åt höger|åt vänster|uppåt|nedåt)/);
  assert.equal(falt(vek(ratt(q)),POS[var_]),at,id);assert.match(q.t,/>\?<\/text>/,id)}});
test('rätt punkt bland A–D',()=>{for(const id of ['3.154','3.157']){const q=F2.get(id);const I=INUT[/in i pappret/.test(q.t)?'in':'ut'];
  const at=q.t.match(/pekar magnetfältet (åt höger|åt vänster|uppåt|nedåt)\?/)[1];const P={A:'ovanför',B:'till höger om',C:'under',D:'till vänster om'};
  for(const p of 'ABCD')assert.equal(falt(I,POS[P[p]])===at,ratt(q)===p,`${id} ${p}`)}});
test('två punkter på var sin sida om ledaren',()=>{for(const id of ['3.155','3.158']){const q=F2.get(id);const I=INUT[/in i pappret/.test(q.t)?'in':'ut'];
  const [,p,r]=q.t.match(/P ligger (.+?) ledaren och punkten Q lika långt (.+?) ledaren/);assert.equal(ratt(q),`${falt(I,POS[p])} i P och ${falt(I,POS[r])} i Q`,id)}});
test('vänd ström vänder fältet, och kraften ger fältets riktning',()=>{
  assert.equal(ratt(F2.get('3.160')),`Det ändras från ${falt(INUT.in,POS.ovanför).slice(3)} till ${falt(INUT.ut,POS.ovanför).slice(3)}.`);
  assert.equal(namn[kors([1,0,0],vek(ratt(F2.get('3.464')))).map(x=>x+0).join(',')],'nedåt')});
test('Fy1: massa och tyngd på månen, resultant mot rörelsen',()=>{
  assert.equal(ratt(F1.get('4.1052')),'80 kg och 130 N');assert.equal(Math.round(80*1.62),130);
  const q=F1.get('4.918');assert.match(q.t,/>Ali 100 N</);assert.match(q.t,/>Bea 80 N</);assert.match(q.t,/>friktion 45 N</);assert.equal(100-80-45,-25);assert.equal(ratt(q),'25 N åt vänster')});
// f'(x) räknas direkt ur frågans formel
const der=q=>{const m=q.t.match(/f'\(x\)=(.+?)\\\)/)[1];return new Function('x','return '+m.replace(/\^/g,'**').replace(/^-\(/,'-1*(').replace(/([)\d])\(/g,'$1*('))};
test('Ma3c: extrempunktens sort stämmer med derivatans tecken',()=>{const sort=new Set();for(const id of ['3.853','3.926','3.978','3.979','3.1112']){const q=C.get(id),f=der(q),a=Number(q.t.match(/där \\\(x=(-?\d+)\\\)/)[1]);
  const v=Math.sign(f(a-.1)),h=Math.sign(f(a+.1));const r=v===h?'En terrasspunkt':v>0?'En maximipunkt':'En minimipunkt';assert.equal(ratt(q),r,id);sort.add(r)}assert.equal(sort.size,3)});
test('Ma3c: intervallen för växande och avtagande stämmer',()=>{const sort=new Set();for(const id of ['3.872','3.927','3.930','3.999','3.1000','3.1111']){const q=C.get(id),f=der(q),vill=/är \\\(f\\\) växande/.test(q.t)?1:-1;
  const r=ratt(q),eller=r.includes('eller'),[a,b]=eller?r.match(/-?\d+/g).map(Number):[Number(r.match(/-?\d+/)[0]),Number(r.match(/-?\d+/g)[1])];
  assert.ok(f(a)===0&&f(b)===0,id);for(const x of [a-1,(a+b)/2,b+1])assert.equal(Math.sign(f(x))===vill,eller?x<a||x>b:x>a&&x<b,`${id} x=${x}`);sort.add(eller+' '+vill)}assert.ok(sort.size>=4)});
test('Ma3c: värdemängder åt båda hållen',()=>{const s=[];for(const id of ['3.894','3.916','3.1025','3.1113']){const q=C.get(id),m=q.t.match(/f\(x\)=(-?)\(x-\d\)\^2\+(\d)/);assert.equal(ratt(q),`\\(y\\${m[1]?'le':'ge'} ${m[2]}\\)`,id);s.push(m[1])}assert.equal(s.filter(Boolean).length,2)});
test('Ma1 0.823 är inte längre samma blandningar som 0.768',()=>{const q=M1.get('0.823');assert.match(q.t,/2:5.*3:7/);assert.ok(3/10>2/7);assert.equal(ratt(q),'Blandning B');assert.equal(ratt(M1.get('0.768')),'Blandning A')});
test('ordet i står utanför formeln',()=>{for(const [k,B] of Object.entries({F1,F2,M1,C,D}))for(const q of B.values())assert.doesNotMatch(JSON.stringify(q),/\\\\\(i\\\\(?:sin|cos|tan|ln)/,`${k} ${q.id}`)});
