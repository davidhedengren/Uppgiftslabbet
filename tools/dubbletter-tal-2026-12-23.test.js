// Kvalitetslyftet omgång 52: kort med samma formler och samma svar som ett annat kort har fått egna tal.
const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');
const UL=path.join(__dirname,'..');
const bank=f=>{const w={};new Function('window',fs.readFileSync(path.join(UL,f),'utf8'))(w);const b=Object.values(w)[0];return new Map((b.uppgifter||b).map(q=>[q.id,q]))};
const B={fy1:bank('uppgifter.js'),fy2:bank('uppgifter2.js'),ma1:bank('uppgifterma1.js'),matf1:bank('uppgiftermatf1.js'),mato1:bank('uppgiftermato1.js'),mato2:bank('uppgiftermato2.js')};
const PAR=[
  ['mato1','1.117','1.48'],['mato1','2.384','1.54'],['mato1','2.384','2.1346'],['mato1','2.567','3.211'],['mato1','3.461','3.59'],['mato1','3.461','3.580'],['mato1','3.123','3.501'],
  ['mato1','3.846','3.127'],['mato1','3.846','3.948'],['mato1','3.839','3.623'],['mato1','3.1417','2.676'],['mato1','1.1262','1.1156'],['mato1','3.1514','1.1159'],['mato1','1.1402','1.1243'],
  ['mato1','3.1436','3.1291'],['mato1','2.1570','3.1291'],['mato1','2.1570','3.1436'],['mato1','2.1451','1.567'],['mato1','4.872','4.426'],['mato1','4.786','4.551'],['mato1','2.1721','2.1576'],
  ['mato1','2.1891','2.1747'],['mato1','4.892','4.873'],['mato1','3.1129','3.504'],['mato1','3.908','3.882'],['mato1','3.1464','3.401'],['mato1','3.1527','3.401'],['mato1','3.1527','3.1464'],
  ['mato2','1.565','1.429'],['mato2','1.277','1.541'],['mato2','1.303','1.211'],['mato2','1.220','1.214'],['mato2','1.745','1.215'],['mato2','1.572','1.216'],['mato2','2.698','1.570'],['mato2','1.689','1.573'],
  ['mato2','1.244','1.515'],['mato2','1.517','1.06'],['mato2','1.240','1.79'],['mato2','1.259','1.449'],['mato2','1.260','1.458'],['mato2','1.597','1.457'],['mato2','3.507','3.444'],['mato2','3.445','3.19'],['mato2','6.10','3.406'],
  ['matf1','4.580','4.57'],['matf1','1.495','1.130'],['matf1','1.729','1.494'],['matf1','1.730','1.498'],['matf1','1.731','1.499'],
  ['ma1','0.1148','0.137'],['ma1','1.1879','1.461'],['ma1','1.1672','1.1051'],['ma1','2.684','2.338'],['ma1','2.686','2.443'],['ma1','4.72','7.47'],['ma1','7.402','0.1035'],['ma1','0.970','7.729'],['ma1','4.409','4.417'],['ma1','4.213','4.445'],
  ['fy1','7.261','7.54'],['fy2','2.520','2.317'],['fy2','6.62','6.330']];
const ord=q=>JSON.stringify([q.rättSvar].flat(9).map(x=>typeof x==='number'?+x.toPrecision(3):x));
test('varje par har olika svar',()=>{for(const [k,a,b] of PAR){const x=B[k].get(a),y=B[k].get(b);assert.ok(x&&y,`${k} ${a} ${b}`);assert.notEqual(ord(x),ord(y),`${k} ${a} har samma svar som ${b}`)}});
test('svarsraden i facit innehåller det rätta svaret',()=>{
  const sista=q=>q.s.slice(q.s.lastIndexOf('Svar:')).replace(/\{,\}/g,',').replace(/\\,|[  ]/g,'').replace(/−/g,'-');
  for(const [k,a] of PAR){const q=B[k].get(a);for(const v of [q.rättSvar].flat(9)){if(typeof v!=='number'||a==='1.1262'||k==='mato2'&&a==='6.10')continue;
    const s=sista(q),tal=(s.match(/-?\d+(?:,\d+)?/g)||[]).map(x=>+x.replace(',','.'));
    assert.ok(tal.some(t=>Math.abs(t-v)<=Math.max(.06,Math.abs(v)*.006)),`${k} ${a}: ${v} finns inte i ${s}`)}}});
test('figurerna till rektangeln under parabeln visar inte svaret',()=>{
  const q=B.mato1.get('3.1527');assert.match(q.t,/3-x\^2/);assert.doesNotMatch(q.t,/12 − x²|12-x/);
  const p=q.t.match(/<polygon points="([\d., ]+)" fill="#b25c17" fill-opacity/)[1].split(' ').map(s=>s.split(',').map(Number));
  const x=(p[2][0]-184)/69,y=(243.9-p[2][1])/64.55;assert.ok(Math.abs(y-(3-x*x))<.03,'hörnet ligger på parabeln');assert.ok(Math.abs(x-1)>.2,'figuren visar läget med störst area');
  assert.match(B.mato1.get('3.1464').t,/27 − x²/);assert.doesNotMatch(B.mato1.get('3.1464').t,/12 (?:−|minus) x/)});
test('Ma4 1.517 frågar mellan −180° och 180° och figuren visar samma intervall',()=>{
  const q=B.mato2.get('1.517');assert.match(q.t,/-180\^\\circ\\le x\\le180\^\\circ/);assert.match(q.s,/>−180<\/text>/);assert.doesNotMatch(q.s,/270/);assert.deepEqual(q.rättSvar,['-90','30','150'])});
