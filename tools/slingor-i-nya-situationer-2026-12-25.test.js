// Omgång 330: slingkorten i Fy2 har egna situationer. Strömriktningen räknas ut ur figuren, inte ur facit.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return new Map(Object.values(w).find(Array.isArray).map(q=>[q.id,q]));};
const F=las('uppgifter2'),M=las('uppgiftermato1');
const svg=q=>q.t.match(/<svg[\s\S]*?<\/svg>/)[0];
// Violetta pilar: [dx,dy]
const pilar=s=>[...s.matchAll(/<path d="M([\d.]+) ([\d.]+)L([\d.]+) ([\d.]+)" stroke="#7C3AED"/g)].map(m=>[+m[3]-m[1],+m[4]-m[2]]);
const strom=eget=>eget>0?'moturs':'medurs'; // eget fält mot betraktaren (+1) ger moturs
test('slingan i ett avgränsat fält',()=>{
  for(const id of ['3.203','3.206']){
    const q=F.get(id),s=svg(q),B=/M\d+ \d+L\d+ \d+M/.test(s)?-1:1; // kryss = in i pappret
    const [dx]=pilar(s)[0],omr=+s.match(/<rect x="(\d+)"[^>]*stroke-dasharray/)[1],sl=+s.match(/<rect x="(\d+)"[^>]*stroke="#8c4517"/)[1];
    const dPhi=Math.sign(dx)*Math.sign(omr-sl); // rörelse mot området ökar flödets storlek
    assert.equal(q.rättSvar,strom(-B*dPhi),id);
  }
  const q=F.get('3.204'),s=svg(q);assert.match(s,/M\d+ \d+L\d+ \d+M/);
  assert.equal(pilar(s).reduce((a,[x,y])=>[a[0]+x,a[1]+y],[0,0]).every(v=>v===0),true); // pilarna trycker in från alla håll
  assert.equal(q.rättSvar,strom(-(-1)*(-1)));
});
test('magneten och slingan',()=>{
  // Sett från magneten. N mot slingan: fältet går bort från betraktaren (−1).
  for(const id of ['3.196','3.205','3.207']){
    const q=F.get(id),s=svg(q),pol=[...s.matchAll(/<text x="(\d+)"[^>]*>([NS])</g)].sort((a,b)=>b[1]-a[1])[0][2],B=pol==='N'?-1:1,[dx]=pilar(s)[0];
    assert.equal(q.rättSvar,strom(-B*Math.sign(dx)),id);assert.match(q.t,/sedd från magneten/);
  }
  // Kraften på slingan: bort från magnetens N betyder nordpol mot magneten.
  for(const id of ['3.223','3.224']){const q=F.get(id),[dx]=pilar(svg(q))[0];assert.equal(q.rättSvar,strom(Math.sign(dx)),id);assert.match(q.t,/framför nordpolen/);}
});
test('korten i området ställer inte samma fråga två gånger',()=>{
  const nyckel=q=>q.t.replace(/<svg[\s\S]*?<\/svg>/g,'').match(/<p>([\s\S]*?)<\/p>/)[1];
  const alla=['3.193','3.194','3.195','3.196','3.203','3.204','3.205','3.206','3.207','3.208'].map(id=>nyckel(F.get(id)));
  assert.equal(new Set(alla).size,10);
});
test('Ma3c 3.869: tangentens skärning med y-axeln',()=>{const q=M.get('3.869'),a=-1;assert.equal(q.rättSvar,4*a*a-3-8*a*a);});
