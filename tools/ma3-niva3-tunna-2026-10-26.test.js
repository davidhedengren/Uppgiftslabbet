'use strict';
/* Ma3 nivå 3 i tunna områden (2026-10-26). Ett block per område. Kontrollerar nivå, format, facit enligt 1.116
   (rubrik i varje steg, svarsrad, inga råa < >), flervalskommentarer, dubblettfacit och räknar om svaren. */
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const c={window:{}};vm.runInNewContext(fs.readFileSync(path.join(__dirname,'..','uppgiftermato1.js'),'utf8'),c);
const B=JSON.parse(JSON.stringify(c.window.BANKMATO1));const get=id=>{const t=B.find(x=>x.id===id);assert.ok(t,id);return t;};
const r=(p,a,b)=>Array.from({length:b-a+1},(_,i)=>`${p}.${a+i}`);
const OMR={deriveringsregler:r(2,1259,1264),derivata_a_x:r(2,1265,1270),forkorta_rationella:r(1,965,970),rationella_uttryck:r(1,971,976),problemlosning_derivata:r(3,1246,1251),integral_area:r(3,1252,1257),areasatsen:r(4,567,572),enhetscirkeln:[...r(4,574,578),'4.604'],trig_ekvationer:[...r(4,579,582),...r(4,605,608)],trig_ratvinkliga:r(4,585,590),sinussatsen_tva_fall:r(4,591,596),primitiva_villkor:r(3,1258,1262),storsta_minsta:r(3,1263,1266),polynomfunktioner:r(1,977,980),tangent_sekant:r(1,981,984),trig_tillampningar:r(4,597,600),algebra_polynom:r(1,985,987),polynom:r(1,988,990),rationella_ekvationer:r(1,991,993),rakna_rationella:r(1,994,995),andringskvoter:r(2,1271,1273),derivata_exponential:r(2,1274,1276),numerisk_derivering:r(2,1277,1278),derivatans_definition:r(2,1279,1280),derivata_polynom:r(2,1281,1282),talet_e:r(2,1283,1284),absolutbelopp:r(1,996,1001),faktorisera_polynom:r(1,1002,1003),andraderivatan:r(3,1267,1268),deriverbarhet:r(3,1269,1270),geometriska_summor:r(4,601,603)};
const v=x=>JSON.stringify(x.rättSvar);
for(const [omr,ids] of Object.entries(OMR))test(`${omr}: ${ids.length} nivå 3-kort med facitkraven uppfyllda`,()=>{
  for(const id of ids){const t=get(id);assert.ok(t.omr===omr||(t.omrTidigare||[]).includes(omr),id); /* 2026-12-17: e- och ln-kort flyttade till sina områden (tools/mato1-exponential-ordning-2026-12-17.py) */assert.equal(t.traningsniva,3,id);assert.equal(t.niva,'C',id);assert.equal(t.poang,'0/1/0',id);assert.equal(t.spel,true,id);
    const steg=[...t.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];assert.ok(steg.length>=2,id);for(const m of steg)assert.match(m[1],/^<p class="facit-rubrik">/,id);
    for(const m of steg)assert.doesNotMatch(m[1],/^<p class="facit-rubrik">(Lös ekvationen|Lös|Kontrollera|Logaritmera|Jämför|Jämför värdena|Beräkna arean|Beräkna funktionsvärdet|Sätt in värdena|Lös ekvationssystemet|Lös andragradsekvationen|Sinussatsen|Ändringskvoten|Förenkla|Beräkna|Beräkna y|Derivera|Svar|Steg \d+|Sätt in|Faktorisera|Multiplicera ut|Kvadratkomplettera|Sätt uttrycken lika|Två lösningar)\.?<\/p>/,`${id}: generisk rubrik`);
    assert.match(t.s,/class="facit-svar"/,id);assert.ok(String(t.ledtrad).replace(/<[^>]+>/g,'').trim().length>=15,id);
    for(const m of (t.t+t.s+t.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g))assert.doesNotMatch(m[1]??m[2],/[<>]/,id);
    if(t.svarstyp==='alternativ'){assert.equal(t.alternativ.filter(a=>a.ratt).length,1,id);assert.ok(!t.alternativ[0].ratt,id);for(const a of t.alternativ)if(!a.ratt)assert.ok(a.kommentar,id);}
    else{const krock=B.filter(w=>w.omr===omr&&w.id!==id&&w.rättSvar!=null&&v(w)===v(t)).map(w=>w.id);assert.deepEqual(krock,[],id);}
    if(t.svarstyp==='flera_delar'){assert.equal(t.svarEtiketter.length,t.rättSvar.length,id);if(t.självrättning!==true)assert.deepEqual(t.självrättning,t.rättSvar.map(()=>true),id);}}
});
const d=(f,x,h=1e-5)=>(f(x+h)-f(x-h))/(2*h);
const nara=(a,b,id)=>assert.ok(Math.abs(a-b)<1e-6,`${id}: ${a} ≠ ${b}`);
test('deriveringsregler: derivatorna räknas om numeriskt',()=>{
  for(const x of get('2.1259').rättSvar)nara(d(x=>x**3-3*x*x+2,x),9,'2.1259');
  nara(d(x=>(x*x+4)/Math.sqrt(x),4),get('2.1260').rättSvar,'2.1260');
  const [x3,y3]=get('2.1261').rättSvar,f3=x=>2*Math.sqrt(x);nara(d(f3,x3),0.5,'2.1261');assert.equal(f3(x3),y3);
  const [v5,tt]=get('2.1262').rättSvar,V=t=>200+30*t-t*t;nara(d(V,5),v5,'2.1262');nara(d(V,tt),0,'2.1262');
  assert.equal(get('2.1263').alternativ.find(a=>a.ratt).txt,'\\(f(x)=x^3-12x\\)');nara(d(x=>x**3-12*x,2),0,'2.1263');
  nara(d(x=>(x**3-4*x)/(x*x),2),get('2.1264').rättSvar,'2.1264');
});
test('derivata_a_x: svaren räknas om',()=>{
  const ln=Math.log;assert.equal(get('2.1265').rättSvar,Math.round(2400*1.035**10*ln(1.035)));
  const t2=ln(4/(40*-ln(0.8)))/ln(0.8),u2=get('2.1266');assert.ok(Math.abs(u2.rättSvar-t2)<=u2.tolerans,'2.1266');
  const u3=get('2.1267');[8*ln(2),8-24*ln(2)].forEach((x,i)=>assert.ok(Math.abs(u3.rättSvar[i]-x)<=u3.tolerans[i],'2.1267'));
  assert.ok(Math.abs(get('2.1268').rättSvar-Math.exp(2))<=get('2.1268').tolerans);
  assert.equal(get('2.1269').alternativ.find(a=>a.ratt).txt,'\\(f^{\\prime}(x)=-\\ln2\\cdot2^{-x}\\)');nara(d(x=>2**-x,1.3),-ln(2)*2**-1.3,'2.1269');
  assert.deepEqual(get('2.1270').rättSvar,[Math.round(10000*1.04**5*ln(1.04)),Math.round(10000*(1.04**6-1.04**5))]);
});
test('forkorta_rationella: förenklingarna prövas i flera punkter',()=>{
  const lika=(f,g,ute,id)=>{for(const x of [-4.5,-1.5,0.5,1.5,3.5,6]){if(ute.includes(x))continue;nara(f(x),g(x),id);}};
  lika(x=>(x*x+5*x)/(x*x+10*x+25),x=>x/(x+5),[],'1.965');assert.deepEqual(get('1.965').rättSvar,['x/(x+5)',[-5]]);
  lika(x=>(x**3-4*x*x+4*x)/(x*x-4),x=>x*(x-2)/(x+2),[],'1.966');assert.deepEqual(get('1.966').rättSvar[1],[-2,2]);
  const x7=get('1.967').rättSvar;nara((x7*x7-x7-6)/(x7*x7-9),0.5,'1.967');
  assert.equal(get('1.968').alternativ.find(a=>a.ratt).txt,'\\(\\dfrac{x-1}{x^2-1}\\)');lika(x=>(x-1)/(x*x-1),x=>1/(x+1),[],'1.968');
  lika(x=>(x*x-6*x+9)/(9-x*x),x=>(3-x)/(x+3),[],'1.969');assert.deepEqual(get('1.969').rättSvar[1],[-3,3]);
  assert.deepEqual(get('1.970').rättSvar,[1,2]);assert.doesNotMatch(get('1.970').t,/<circle/);
});
test('rationella_uttryck: svaren räknas om',()=>{
  const [n0,ute]=get('1.971').rättSvar;assert.equal(n0-3,0);assert.notEqual(n0*n0-4,0);for(const x of ute)assert.equal(x*x-4,0);
  const [c,x2]=get('1.972').rättSvar;assert.equal(4+8+c,0);assert.equal(x2*x2+4*x2+c,0);assert.notEqual(x2,2);
  const n=get('1.973').rättSvar;assert.equal((5000+40*n)/n,65);
  assert.equal(get('1.974').alternativ.find(a=>a.ratt).txt,'\\(a\\) måste vara större än 0');
  for(const x of get('1.975').rättSvar)assert.ok(x-1===0||x*x-4*x===0);
  assert.equal(get('1.976').alternativ.find(a=>a.ratt).txt,'\\(\\dfrac{x+3}{x^2-3x}\\)');
});
test('problemlosning_derivata: svaren räknas om',()=>{
  const v=t=>8*t-3*t*t,[t1,v1]=get('3.1246').rättSvar;assert.ok(Math.abs(t1-4/3)<0.005&&Math.abs(v1-16/3)<0.005);for(let t=0.01;t<=2.5;t+=0.01)assert.ok(v(t)>0&&v(t)<=16/3+1e-12);
  assert.equal(get('3.1247').rättSvar,12-1.5*2);
  const [x,y]=get('3.1248').rättSvar,f=x=>x*x-2*x,tan=a=>X=>f(a)+d(f,a)*(X-a);nara(tan(3)(x),y,'3.1248');nara(tan(-1)(x),y,'3.1248');
  const V=x=>-0.5*x*x+80*x-1200,[m,xm]=get('3.1249').rättSvar;nara(d(V,50),m,'3.1249');nara(d(V,xm),0,'3.1249');
  const s=t=>6*t-0.75*t*t,[ts,ss]=get('3.1250').rättSvar;nara(d(s,ts),0,'3.1250');assert.equal(s(ts),ss);
  assert.equal(get('3.1251').alternativ.find(a=>a.ratt).txt,'\\(f(2)=5\\) och \\(f^{\\prime}(2)=3\\)');
});
test('integral_area: svaren räknas om',()=>{
  const F=x=>x**3/3-4*x;nara(get('3.1252').rättSvar,-(F(2)-F(0))+(F(3)-F(2)),'3.1252');
  const a=get('3.1253').rättSvar;assert.equal(a*a-1,120);assert.ok(a>1);
  const b=get('3.1254').rättSvar,G=x=>x**4/4+5*x;nara(G(b)-G(-b),130,'3.1254');
  assert.equal(get('3.1255').rättSvar,(12*6-36));
  assert.equal(get('3.1256').rättSvar,2+3);
  assert.equal(get('3.1257').alternativ.find(a=>a.ratt).txt,'\\(\\displaystyle \\int_0^1x^3\\,dx\\) &lt; \\(\\displaystyle \\int_0^1x^2\\,dx\\) &lt; \\(\\displaystyle \\int_0^1x\\,dx\\)');
});
test('areasatsen: svaren räknas om',()=>{
  const sin=v=>Math.sin(v*Math.PI/180),ar=(a,b,v)=>a*b*sin(v)/2;
  const u1=get('4.567');assert.ok(Math.abs(u1.rättSvar-ar(14,9,110)*85)<=u1.tolerans);
  const u2=get('4.568');assert.ok(Math.abs(u2.rättSvar-5*ar(5,5,72))<=u2.tolerans);
  const u3=get('4.569');assert.ok(Math.abs(u3.rättSvar-(2*ar(5,7,60)+2*ar(5,7,120)))<=u3.tolerans);
  assert.equal(get('4.570').rättSvar,24/3);
  assert.equal(get('4.571').alternativ.find(a=>a.ratt).txt,'Sidorna 5 och 9 med vinkeln 90°');
  for(const v of get('4.572').rättSvar)nara(ar(5,8,v),ar(5,8,90)/2,'4.572');
  for(const id of r(4,567,572))assert.deepEqual(get(id).kurs,['1c'],id);
});
test('enhetscirkeln: svaren räknas om',()=>{
  const g=v=>v*Math.PI/180,S=v=>Math.sin(g(v)),C=v=>Math.cos(g(v));
  // 4.573 (trigonometriska ettan som identitet) flyttad till Ma4 2026-10-26; 4.604 ersätter den.
  const u1=get('4.604');assert.deepEqual(u1.rättSvar,['3/5','-4/5']);nara((3/5)**2+(-4/5)**2,1,'4.604');nara((3/5)/(-4/5),-3/4,'4.604');
  const u2=get('4.574');[C(140),C(220),C(320)].forEach((x,i)=>assert.ok(Math.abs(u2.rättSvar[i]-x)<=u2.tolerans[i]+0.0005,'4.574'));
  const u3=get('4.575'),[y,v]=u3.rättSvar;assert.ok(Math.abs(y+Math.sqrt(1-0.28**2))<=u3.tolerans[0]);assert.ok(Math.abs(v-(360-Math.acos(0.28)*180/Math.PI))<=u3.tolerans[1]);
  assert.equal(get('4.576').rättSvar,'-1/4');nara(S(150)*C(300)+C(135)*S(45),-0.25,'4.576');
  assert.equal(get('4.577').alternativ.find(a=>a.ratt).txt,'130°');nara(S(130),S(50),'4.577');nara(C(130),-C(50),'4.577');
  const u6=get('4.578');assert.ok(Math.abs(u6.rättSvar+Math.sqrt(0.84))<=u6.tolerans);
});
test('trig_ekvationer: lösningarna prövas i ekvationerna',()=>{
  const DEGX=x=>x*180/Math.PI;
  const g=v=>v*Math.PI/180,S=v=>Math.sin(g(v)),C=v=>Math.cos(g(v)),T=v=>Math.tan(g(v));
  const u1=get('4.579');for(const x of u1.rättSvar)assert.ok(Math.abs(3*S(x)-1-0.2)<0.01,'4.579');
  for(const x of get('4.580').rättSvar)nara(2*S(x)+Math.sqrt(3),0,'4.580');
  for(const x of get('4.581').rättSvar)nara(T(x),Math.sqrt(3),'4.581');
  for(const x of get('4.582').rättSvar)nara(20-18*C(x),11,'4.582');
  // 4.583 och 4.584 (period och sinuskurvan) flyttade till Ma4 2026-10-26; 4.605–4.608 ersätter dem.
  const u5=get('4.605');u5.rättSvar.forEach((x,i)=>assert.ok(Math.abs(x-[DEGX(Math.acos(-0.3)),360-DEGX(Math.acos(-0.3))][i])<=u5.tolerans[i],'4.605'));
  for(const x of get('4.606').rättSvar)nara(Math.sqrt(3)*T(x)+1,0,'4.606');
  const u7=get('4.607');u7.rättSvar.forEach((x,i)=>assert.ok(Math.abs(x-[DEGX(Math.asin(0.6)),180-DEGX(Math.asin(0.6))][i])<=u7.tolerans[i],'4.607'));for(const x of u7.rättSvar)assert.ok(Math.abs(60+35*S(x)-81)<0.05,'4.607');
  assert.equal(get('4.608').alternativ.find(a=>a.ratt).txt,'\\(k=1\\)');
  for(const id of [...r(4,579,582),...r(4,605,608)])for(const x of [get(id).rättSvar].flat())if(typeof x==='number'&&x>2)assert.ok(x>=0&&x<360,id);
});
const G=v=>v*Math.PI/180,SIN=v=>Math.sin(G(v)),COS=v=>Math.cos(G(v)),TAN=v=>Math.tan(G(v)),DEG=x=>x*180/Math.PI;
const inom=(u,i,x)=>{const a=[u.rättSvar].flat()[i],t=[u.tolerans].flat()[i]??0;assert.ok(Math.abs(a-x)<=t+1e-9,`${u.id}[${i}]: ${a} ≠ ${x}`);};
test('trig_ratvinkliga: svaren räknas om',()=>{
  const u1=get('4.585');inom(u1,0,DEG(Math.acos(1.8/5)));inom(u1,1,Math.sqrt(25-1.8**2));
  inom(get('4.586'),0,40/TAN(12)-40/TAN(20));inom(get('4.587'),0,5/TAN(20));
  assert.deepEqual(get('4.588').rättSvar,['4','4*sqrt(3)']);nara(8*SIN(30),4,'4.588');nara(8*COS(30),4*Math.sqrt(3),'4.588');
  const u5=get('4.589');inom(u5,0,DEG(Math.atan(0.08)));inom(u5,1,2500*Math.sin(Math.atan(0.08)));
  inom(get('4.590'),0,DEG(Math.atan(20/Math.hypot(40,30))));
});
test('sinussatsen_tva_fall: svaren räknas om',()=>{
  const B=DEG(Math.asin(9*SIN(35)/6)),c=[180-35-B,B-35].map(C=>6*SIN(C)/SIN(35)).sort((a,b)=>a-b),u1=get('4.591');
  [...u1.rättSvar].sort((a,b)=>a-b).forEach((x,i)=>assert.ok(Math.abs(x-c[i])<=0.1,'4.591'));
  const u2=get('4.592');inom(u2,0,10*SIN(50));assert.equal(u2.rättSvar[1],10);
  assert.equal(get('4.593').alternativ.find(a=>a.ratt).txt,'Det finns exakt en triangel');assert.ok(110+(180-DEG(Math.asin(8*SIN(110)/12)))>180);
  const B4=DEG(Math.asin(8*SIN(25)/5)),C4=[180-25-B4,B4-25].sort((a,b)=>a-b),u4=get('4.594');[...u4.rättSvar].sort((a,b)=>a-b).forEach((x,i)=>assert.ok(Math.abs(x-C4[i])<=0.1,'4.594'));
  nara(12*SIN(30)/6,1,'4.595');assert.equal(get('4.595').rättSvar,90);
  const B6=DEG(Math.asin(9*SIN(32)/6));inom(get('4.596'),0,27*SIN(180-32-B6));
});
test('primitiva_villkor och storsta_minsta: svaren räknas om',()=>{
  const s=t=>6*t-t*t+4;nara(d(s,2),6-4,'3.1258');assert.equal(s(0),4);assert.equal(get('3.1258').rättSvar,s(5));
  const f=x=>x**3-2*x*x+5;nara(d(f,1.5),3*2.25-6,'3.1259');assert.equal(f(2),5);assert.equal(get('3.1259').rättSvar,f(3));
  assert.equal(get('3.1260').rättSvar,'x^3+2x');const F=x=>x**3+2*x;nara(d(F,1),5,'3.1260');assert.equal(F(1),3);
  const V=t=>50+20*t-2*t*t,[tm,vm]=get('3.1261').rättSvar;nara(d(V,tm),0,'3.1261');assert.equal(V(tm),vm);
  assert.equal(get('3.1262').alternativ.find(a=>a.ratt).txt,'\\(F(5)-G(5)=3\\)');
  const L=x=>x*(30-2*x)**2,[x1,v1]=get('3.1263').rättSvar;assert.equal(L(x1),v1);for(let x=0.1;x<15;x+=0.1)assert.ok(L(x)<=v1+1e-9);
  const g=x=>x**3-6*x*x+9*x,xs=[];for(let x=0;x<=5.0001;x+=0.001)xs.push(g(x));assert.deepEqual(get('3.1264').rättSvar,[Math.round(Math.max(...xs)),Math.round(Math.min(...xs))+0]);
  const A=x=>x*(36-2*x);let m=0;for(let x=0;x<=18;x+=0.01)m=Math.max(m,A(x));nara(m,get('3.1265').rättSvar,'3.1265');
  assert.match(get('3.1266').alternativ.find(a=>a.ratt).txt,/eller i en ändpunkt/);
});
test('polynomfunktioner och tangent_sekant: svaren räknas om',()=>{
  assert.equal(get('1.977').rättSvar,'(x+1)(x-5)');const f1=x=>(x+1)*(x-5);assert.equal(f1(0),-5);assert.ok(f1(-1)===0);
  assert.equal(get('1.978').rättSvar,'2x^2(x-3)');assert.equal(2*1*(1-3),-4);
  assert.equal(get('1.979').rättSvar,'-2(x-2)(x-8)');assert.equal(-2*(5-2)*(5-8),18);
  inom(get('1.980'),0,-(1/40)*5*(5-40));
  assert.equal(get('1.981').rättSvar,(16-1)/3/2);
  const g=x=>0.5*x*x;assert.deepEqual(get('1.982').rättSvar,[(g(3)-g(1))/2,3]);nara(d(g,3),3,'1.982');
  const s=t=>5*t*t,h=get('1.983').rättSvar;nara((s(2+h)-s(2))/h,21,'1.983');
  assert.equal(get('1.984').alternativ.find(a=>a.ratt).txt,'gränsvärdet av \\(\\dfrac{f(a+h)-f(a)}{h}\\) när \\(h\\) går mot 0');
});
test('trig_tillampningar: svaren räknas om',()=>{
  const D=DEG(Math.acos((35**2+25**2-50**2)/(2*35*25)));inom(get('4.597'),0,600+0.5*35*25*SIN(D));
  inom(get('4.598'),0,5*SIN(30)/SIN(40));
  inom(get('4.599'),0,2000*SIN(50)/SIN(95)*SIN(35));
  assert.equal(get('4.600').alternativ.find(a=>a.ratt).txt,'Sinussatsen med vinkeln \\(C\\)');
});
test('kap 1 omgång 3: svaren räknas om',()=>{
  for(const x of [-2,0.5,3])nara((x+3)**2-(x-3)**2,12*x,'1.985');assert.equal(get('1.985').rättSvar,'12x');
  for(const x of [1,2.5,7])nara((x+4)*(x+1)-x*x,5*x+4,'1.986');
  const [a,b]=get('1.987').rättSvar;for(const x of [-1,2,4])nara((x+a)**2,x*x+10*x+b,'1.987');
  assert.deepEqual(get('1.988').rättSvar,[5,3]);assert.equal(get('1.989').alternativ.find(a=>a.ratt).txt,'Grad 3');
  const [a3,p1]=get('1.990').rättSvar,P=x=>2*x**3-x*x+a3;assert.equal(P(2),15);assert.equal(P(-1),p1);
  const x1=get('1.991').rättSvar;nara(3/(x1-1),2/(x1+1),'1.991');
  const x2=get('1.992').rättSvar;assert.notEqual(x2-3,0);nara(x2*x2/(x2-3),9/(x2-3),'1.992');
  const v=get('1.993').rättSvar;nara(30/v-30/(v+5),1,'1.993');
  for(const x of [0.5,4,7])nara((x*x-4)/(x+3)/((x-2)/(x*x-9)),(x+2)*(x-3),'1.994');
  for(const x of [0.5,3])nara(1/x-1/(x+2),2/(x*(x+2)),'1.995');
});
test('kap 2 omgång 3: svaren räknas om',()=>{
  assert.deepEqual(get('2.1271').rättSvar,[(13150-12400)/3,(14650-13150)/5]);
  const T=t=>0.25*t*t-4.5*t+22;assert.equal(get('2.1272').rättSvar,(T(6)-T(2))/4);
  inom(get('2.1273'),0,(500*2**5-500*2**2)/3);
  inom(get('2.1274'),0,50*Math.exp(1.5));
  const f=x=>12*Math.exp(-0.25*x);nara(d(f,2)/f(2),get('2.1275').rättSvar[1],'2.1275');assert.equal(get('2.1275').rättSvar[0],f(0));
  nara(get('2.1276').rättSvar,0.12*40,'2.1276');
  inom(get('2.1277'),0,(38.44-33.64)/0.2);
  const u=get('2.1278');/* 2026-12-17: inget e före talet_e (tools/mato1-kap2-forkunskaper-2026-12-17.py) */const x0=Math.log(3/Math.log(2))/Math.log(2);inom(u,0,x0);inom(u,1,2**x0-3*x0);
  nara(d(x=>x*x+3*x,2),get('2.1279').rättSvar,'2.1279');
  assert.equal(get('2.1280').rättSvar,'1/6');nara(d(Math.sqrt,9),1/6,'2.1280');
  const g=x=>2*x**3+3*x*x-12*x,[a1,b1]=get('2.1281').rättSvar;nara(d(g,a1),0,'2.1281');nara(d(g,b1),0,'2.1281');assert.ok(d(g,(a1+b1)/2)<0);
  const [a,b]=get('2.1282').rättSvar,h=x=>x**3+a*x*x+b*x;nara(d(h,1),0,'2.1282');assert.equal(h(1),-2);
  inom(get('2.1283'),0,Math.log(3)/2);
  inom(get('2.1284'),0,Math.log(0.2)/-0.25);
});
test('Trigonometri ingår inte i Ma3b: de nya trigonometrikorten är bara Ma3c',()=>{
  for(const id of [...r(4,574,582),...r(4,585,600),...r(4,604,608)])assert.deepEqual(get(id).kurs,['1c'],id);
});
test('Ma3b-omgången: svaren räknas om och kursmärkningen stämmer',()=>{
  for(const x of get('1.996').rättSvar)assert.equal(Math.abs(2*x-5),7);
  const x2=get('1.997').rättSvar;assert.equal(Math.abs(x2-3),Math.abs(x2+1));
  const x3=get('1.998').rättSvar;assert.equal(Math.abs(x3+1),2*x3-5);
  for(const x of get('1.999').rättSvar)assert.equal(Math.abs(x+1),0.5*x+2);
  assert.equal(get('1.1000').alternativ.find(a=>a.ratt).txt,'Ingen lösning');
  for(const T of get('1.1001').rättSvar)nara(Math.abs(T-21),2.5,'1.1001');
  for(const x of [-1,2,5]){nara(x*(x-3)**2,x**3-6*x*x+9*x,'1.1002');nara((x-2)**2*(x+2),x**3-2*x*x-4*x+8,'1.1003');}
  const f=x=>x**3-9*x*x+4;nara(d(x=>d(f,x),get('3.1267').rättSvar,1e-3),0,'3.1267');
  const g=x=>x**4-8*x*x;assert.deepEqual(get('3.1268').rättSvar,[g(0),g(2)]);
  const [a,v,h]=get('3.1269').rättSvar;assert.equal(1+a,3*1-1);assert.deepEqual([v,h],[2,3]);
  assert.deepEqual([...get('3.1270').rättSvar].sort((p,q)=>p-q),[-1,3]);
  assert.equal(get('4.601').rättSvar,5*(2**10-1));assert.ok(Math.abs(get('4.602').rättSvar-3*(1.5**8-1)/0.5)<=0.5);
  const k=get('4.603').rättSvar;assert.equal(2+2*k+2*k*k,42);
  for(const id of r(1,996,1001))assert.deepEqual(get(id).kurs,['1c'],id);
  for(const id of r(4,601,603))assert.deepEqual(get(id).kurs,['1b'],id);
  for(const id of ['1.1002','1.1003'])assert.equal(get(id).svarFormat,'faktoriserat',id);
});
