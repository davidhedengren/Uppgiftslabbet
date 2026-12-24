// Omgång 191: när Kunskapsgymmet visar en del ensam står det givna före frågan.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const BANK={fy1:las('uppgifter'),fy2:las('uppgifter2'),ma1:las('uppgifterma1'),matf1:las('uppgiftermatf1'),mato1:las('uppgiftermato1'),mato2:las('uppgiftermato2')};

test('inget givet mellanresultat står i kursiv efter frågan',()=>{
  const fel=[];
  for(const [k,b] of Object.entries(BANK)) for(const q of b) for(const d of q.spelDelar||[])
    if(/<p><em>[^<]*<\/em><\/p>/.test(d.t||'')||/Du kan använda (?:att )?\\\(/.test((d.t||'').replace(/<[^>]+>/g,''))) fel.push(`${k} ${q.id}${d.etikett}`);
  assert.deepEqual(fel,[]);
});
test('listans delar har den nya frågan, och inledningen ligger först i delen',()=>{
  let kurs='',n=0;
  for(const rad of fs.readFileSync(path.join(__dirname,'givet-fore-fragan-delkort-2026-12-24.txt'),'utf8').split(/\r?\n/)){
    if(rad.startsWith('# ')){kurs=rad.slice(2).trim();continue} if(!rad.trim()) continue;
    const i=rad.indexOf(' |'),id=rad.slice(0,i-1),del=rad[i-1],ny=rad.slice(i+2).trim(),q=BANK[kurs].find(x=>x.id===id); n++;
    if(del==='i'){assert.equal(q.spelIntro,ny?`<p>${ny}</p>`:'',`${kurs} ${id}`);continue}
    const d=q.spelDelar.find(x=>x.etikett===del);
    assert.ok(d.t.includes(`<p>${ny}</p>`),`${kurs} ${id}${del}`);
    if(q.spelIntro!=null) assert.ok(d.t.startsWith(q.spelIntro));
    if(d.fraga!=null) assert.equal(d.fraga,ny);
  }
  assert.ok(n>100);
});
test('kronan i Fy1 6.469 väger 14,4 N och har densiteten 12 000 kg/m³',()=>{
  const q=BANK.fy1.find(x=>x.id==='6.469'); assert.match(q.t,/En krona väger 14,4 N i luft och 13,2 N i vatten/);
  assert.equal(Math.round(1000*14.4/(14.4-13.2)),12000);
});
