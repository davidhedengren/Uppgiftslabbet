// Omgång 333: spolkorten i Fy2. Riktningen räknas ut från pilarna i figuren, inte från facit.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgifter2.js'),'utf8'))(w);
const Q=new Map(Object.values(w).find(Array.isArray).map(q=>[q.id,q]));
// Pilspetsen är polygonens första hörn och pilens bas de två andra. Kryssprodukten med radien ger varvriktningen.
const moturs=id=>{const s=Q.get(id).t,t=[...s.matchAll(/<polygon points="([^"]+)"/g)].map(m=>{
  const [a,b,c]=m[1].split(' ').map(p=>p.split(',').map(Number)),x=(a[0]+b[0]+c[0])/3-180,y=(a[1]+b[1]+c[1])/3-115;
  const h=[a,b,c].map((p,i,l)=>{const o=l.filter((_,j)=>j!==i);return [p,Math.hypot(o[0][0]-o[1][0],o[0][1]-o[1][1]),[(o[0][0]+o[1][0])/2,(o[0][1]+o[1][1])/2]];}).sort((u,v)=>Math.abs((v[0][0]-v[2][0])*-y+(v[0][1]-v[2][1])*x)-Math.abs((u[0][0]-u[2][0])*-y+(u[0][1]-u[2][1])*x))[0];
  return Math.sign(x*(h[0][1]-h[2][1])-y*(h[0][0]-h[2][0]));});
  assert.equal(t.length,4,id);assert.equal(new Set(t).size,1,id);return t[0]<0;}; // y nedåt i svg
const ratt=id=>Q.get(id).alternativ.filter(a=>a.ratt).map(a=>a.txt)[0];
test('figurernas pilar och beskrivning säger samma sak',()=>{
  for(const id of ['3.185','3.186','3.187','3.188','3.189','3.190','3.191','3.192','3.211','3.212','3.217','3.218'])
    assert.match(Q.get(id).t.match(/aria-label="([^"]*)"/)[1],moturs(id)?/moturs$/:/medurs$/,id);
});
test('fältets riktning följer strömmen',()=>{
  assert.equal(ratt('3.189'),moturs('3.189')?'rakt uppåt':'rakt nedåt');
  for(const id of ['3.185','3.186','3.187','3.188','3.190'])assert.equal(ratt(id),moturs(id)?'ut ur pappret':'in i pappret',id);
  assert.equal(moturs('3.191'),true);assert.equal(ratt('3.191'),'Strömmen vänds.');
  assert.equal(moturs('3.192'),false);assert.equal(ratt('3.192'),'Strömmen går moturs, fältet mot dig.');
  for(const id of ['3.211','3.212'])assert.equal(Q.get(id).rättSvar,moturs(id)?'ut ur bildplanet':'in i bildplanet',id);
  for(const id of ['3.217','3.218'])assert.equal(Q.get(id).rättSvar,moturs(id)?'sydpol':'nordpol',id); // nålens pol
});
test('inga två kort i området har samma text och samma strömriktning',()=>{
  const sett={};for(const q of Q.values())if(q.omr==='spolar'){const n=q.t.replace(/<svg[\s\S]*?<\/svg>/g,m=>(m.match(/aria-label="([^"]*)"/)||[])[1]||'').replace(/<[^>]+>/g,' ');assert.ok(!sett[n],`${q.id} och ${sett[n]}`);sett[n]=q.id;}
});
