// Omgång 88: ledtrådarna frågar efter första steget i stället för att skriva ut det (2026-12-23).
const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');
const {execFileSync}=require('node:child_process');
const w={};for(const f of ['uppgifter','uppgifterma1','uppgiftermatf1','uppgiftermato1','uppgiftermato2'])new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);
const Q=(b,id)=>w[b].find(q=>q.id===id);const ren=h=>String(h||'').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const ledtradar=q=>[q.ledtrad,...(q.spelDelar||[]).map(d=>d.ledtrad)].filter(Boolean).map(ren);

test('ledtrådarna skriver inte ut volymfunktionen, vinkelomskrivningen eller formeln',()=>{
  for(const [b,id,rx] of [['BANKMATO2','2.84',/V\(x\)=/],['BANKMATO2','2.121',/V\(x\)=/],['BANKMATO2','1.125',/180/],['BANKMATO2','1.566',/180/],['BANKMATO2','4.403',/x-2/],['BANKMATO1','4.150',/360/],['BANKMATO1','4.281',/180/],['BANKMATO1','4.429',/180/],['BANKMATO1','4.213',/180/],['BANKMATO1','3.875',/t\^3/],['BANKMATO1','2.574',/x\^2\+bx/],['BANKMATO1','1.1158',/\(x\+1\)/],['BANKMATO1','4.498',/sin/],['BANKMA1','3.61',/1\{,\}152/],['BANKMATF1','2.327',/16/]])
    for(const l of ledtradar(Q(b,id)))assert.doesNotMatch(l,rx,b+' '+id);
});
test('de omskrivna ledtrådarna är frågor och riktigt skriven matematik',()=>{
  const src=fs.readFileSync(path.join(__dirname,'ledtradar-utan-forsta-steget-2026-12-23.py'),'utf8');assert.doesNotMatch(src,/\\'/);
  for(const b of ['BANKMATO1','BANKMATO2'])for(const q of w[b])for(const l of ledtradar(q)){assert.match(l,/\?/,q.id);assert.equal((l.match(/\\\(/g)||[]).length,(l.match(/\\\)/g)||[]).length,q.id);}
});
test('varje deriveringsdel har en egen ledtråd',()=>{
  for(const id of ['2.18','2.22','2.26','2.207','2.248']){const l=Q('BANKMATO1',id).spelDelar.map(d=>d.ledtrad);assert.equal(new Set(l).size,l.length,id);for(const x of l)assert.doesNotMatch(x,/cx\^n/,id);}
});
test('facit säger en andel och inte ”gånger så liten”',()=>{
  for(const [b,id] of [['BANKMA1','0.894'],['BANKMA1','0.103'],['BANK','6.58'],['BANK','8.666'],['BANK','8.901']])assert.doesNotMatch(JSON.stringify(Q(b,id)),/gånger så (lite[nt]|kort)/,id);
  assert.match(Q('BANKMA1','2.683').s,/y=5-0=5/);
});
test('skriptet är inkört',()=>{
  const ut=execFileSync('python',['-X','utf8',path.join(__dirname,'ledtradar-utan-forsta-steget-2026-12-23.py')],{encoding:'utf8'});assert.doesNotMatch(ut,/objekt ändrade/);
});
