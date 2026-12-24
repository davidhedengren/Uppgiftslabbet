// Omgång 198: sträckor som frågan mäter i cm eller mm besvaras i cm eller mm.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const B={fy1:las('uppgifter'),fy2:las('uppgifter2')};
const rad=s=>[...s.matchAll(/<strong>Svar:<\/strong>([\s\S]*?)<\/p>/g)].map(m=>m[1].replace(/<[^>]+>/g,'').replace(/\u00a0/g,' ').trim());
const V=[['fy1','4.732',1,'cm',3,'3,00 cm'],['fy1','5.490',null,'cm',4.5,'4,5 cm'],['fy1','6.433',null,'cm',5.0919,'5,1 cm'],['fy1','6.539',1,'mm',2.0952,'2,10 mm'],
['fy2','2.510',0,'cm',-4.92076,'−4,9 cm'],['fy2','2.535',0,'cm',5.5407,'5,5 cm'],['fy2','2.122',0,'cm',9,'9,0 cm'],['fy2','3.336',2,'mm',2.7846,'2,8 mm'],['fy2','3.338',0,'mm',9.8927,'9,9 mm'],
['fy2','3.339',0,'mm',1.22568,'1,2 mm'],['fy2','3.341',null,'cm',1.08562,'1,1 cm'],['fy2','3.344',2,'cm',1.113816,'1,1 cm'],['fy2','2.443',1,'cm',10,'10,0 cm'],['fy2','2.443',3,'cm',2.5,'2,50 cm'],
['fy2','2.446',1,'cm',1.5,'1,5 cm'],['fy2','3.350',null,'mm',.5,'0,50 mm'],['fy2','2.385',1,'cm',4.25,'4,25 cm'],['fy2','3.396',1,'cm',7.2,'7,20 cm']];
for(const [k,id,nr,enhet,tal,text] of V) test(`${k} ${id}${nr===null?'':'abcd'[nr]} svarar ${text}`,()=>{
  const q=B[k].find(x=>x.id===id),f=x=>nr===null?x:x[nr];
  assert.equal(f(q.svarEnhet),enhet); assert.ok(Math.abs(f(q.rättSvar)-tal)<Math.abs(tal)*1e-3,`${f(q.rättSvar)}`);
  assert.ok(f(q.tolerans)<=Math.abs(tal)*.05); const r=rad(q.s),i=Math.min(nr??0,r.length-1); assert.ok(r[i].includes(text),r[i]);
  if(nr!==null&&q.spelDelar) assert.ok(rad(q.spelDelar[nr].s)[0].includes(text));
});
const pl=s=>s.replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/[\s\u00a0]+/g,' ');
test('sträckor under en decimeter skrivs inte bara i meter när frågan har cm eller mm',()=>{
  for(const k in B) for(const q of B[k]) { if(q.historisk||q.id==='8.105') continue; if(/\d (cm|mm)(?![\p{L}²³])/u.test(pl(q.t))) for(const r of rad(q.s)) if(!/alltså/.test(r)) assert.doesNotMatch(r,/(?<![\d,])0,0\d+ m(?![\p{L}\/²³·])/u,k+q.id); }
});
