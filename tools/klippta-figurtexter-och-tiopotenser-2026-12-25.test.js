// Omgång 274: ingen figurtext klipps av kanten, och svaret skrivs i tiopotens när uträkningen gör det.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(q=>!q.historisk)};
const FY1=las('uppgifter'),FY2=las('uppgifter2');

test('ett svar har aldrig fler nollor än att det går att läsa',()=>{
  const fel=[];
  for(const [kurs,bank] of [['fy1',FY1],['fy2',FY2]]) for(const q of bank)
    for(const m of (q.s||'').matchAll(/<strong>Svar:<\/strong>(.*?)<\/p>/g)) if(/\d(?:[ \u00a0]000){3}|0(?:,|\{,\})0{5}/.test(m[1])) fel.push(`${kurs} ${q.id}: ${m[1]}`);
  assert.deepEqual(fel,[]);
});

test('index i figurerna får plats ovanför nederkanten',()=>{
  const fel=[];
  for(const [kurs,bank] of [['fy1',FY1],['fy2',FY2]]) for(const q of bank) for(const m of (q.t+(q.s||'')).matchAll(/<svg[^>]*viewBox="([-\d. ]+)"[\s\S]*?<\/svg>/g)){
    if(m[0].includes('transform=')) continue;
    const [, y0,, h]=m[1].split(' ').map(Number);
    for(const t of m[0].matchAll(/<text x="[-\d.]+" y="([-\d.]+)"[^>]*font-size="([\d.]+)"[^>]*>[^<]*<tspan baseline-shift="sub"/g))
      if(+t[1]+0.5*+t[2]>y0+h+1) fel.push(`${kurs} ${q.id}: ${t[1]} av ${y0+h}`);
  }
  assert.deepEqual(fel,[]);
});

test('komposanten längs backen heter Fx även i figuren',()=>{
  for(const q of FY1) for(const m of (q.t+(q.s||'')).matchAll(/<text[^>]*>([\s\S]*?)<\/text>/g)) assert.doesNotMatch(m[1],/∥|⊥/,q.id);
  assert.doesNotMatch(FY1.find(q=>q.id==='4.676').t+FY1.find(q=>q.id==='4.677').t,/F_R/);
});
