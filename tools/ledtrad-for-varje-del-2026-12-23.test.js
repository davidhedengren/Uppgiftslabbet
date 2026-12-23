// Omgång 89: ledtråden handlar om den del som eleven löser (2026-12-23).
const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');
const {execFileSync}=require('node:child_process');
const w={};for(const f of ['uppgifter','uppgifter2'])new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);
const Q=(b,id)=>w[b].find(q=>q.id===id);

test('delarna i de rättade korten har var sin ledtråd',()=>{
  const lika=[['BANK','2.1 2.2 2.9 2.45 2.69 2.162 2.173 3.2 3.20 3.35 3.39 3.44 3.48 3.50 3.53 3.236 3.239 3.151 4.206 4.230 4.303 5.20 5.480 5.588 6.464 7.31 9.329 9.341'],['BANK2','2.370 4.367 4.398 4.430 4.442 4.468 4.483 6.51 6.57 1.89']];
  for(const [b,ids] of lika)for(const id of ids.split(' ')){const l=Q(b,id).spelDelar.map(d=>d.ledtrad);assert.equal(new Set(l).size,l.length,b+' '+id);for(const x of l)assert.match(x,/\?/,id);}
});
test('ledtrådens tal finns i frågan',()=>{
  assert.match(Q('BANK','2.117').ledtrad,/88,0 g titan/);
  const a=Q('BANK','9.341').spelDelar[0];assert.match(a.ledtrad,/8,0 PBq/);assert.doesNotMatch(a.ledtrad,/150/);
  assert.doesNotMatch(Q('BANK','3.2').spelDelar[1].ledtrad,/380/);
});
test('skriptet är inkört',()=>{
  const ut=execFileSync('python',['-X','utf8',path.join(__dirname,'ledtrad-for-varje-del-2026-12-23.py')],{encoding:'utf8'});assert.doesNotMatch(ut,/objekt ändrade|finns inte/);
});
