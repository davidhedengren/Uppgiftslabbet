// Omgång 193: villkoret står före frågan i enkla kort. Ett ensamt "Bortse från …" får stå sist.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const BANK={fy1:las('uppgifter'),fy2:las('uppgifter2'),ma1:las('uppgifterma1'),matf1:las('uppgiftermatf1'),mato1:las('uppgiftermato1'),mato2:las('uppgiftermato2')};
const ren=t=>(t||'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/[\s\u00a0]+/g,' ').trim();

test('ingen enkel fråga följs av "Anta att …" eller "Räkna med att …"',()=>{
  const fel=[];
  for(const [k,b] of Object.entries(BANK)) for(const q of b){
    if(q.historisk||q.spelDelar?.length||/<ol|a\)/.test(q.t)) continue;
    const m=ren(q.t).split(/(?<=[.?])\s+(?=[A-ZÅÄÖ])/), sist=m.findLastIndex(x=>/\?$/.test(x));
    if(sist>=0&&m.slice(sist+1).some(x=>/^(Anta|Räkna med) (att|konstant)\b/.test(x))) fel.push(`${k} ${q.id}: ${m.slice(sist).join(' ').slice(0,140)}`);
  }
  assert.deepEqual(fel,[]);
});
test('listans villkor står före frågan',()=>{
  let kurs='',n=0;
  for(const rad of fs.readFileSync(path.join(__dirname,'villkor-fore-fragan-2-2026-12-24.txt'),'utf8').split(/\r?\n/)){
    if(rad.startsWith('# ')){kurs=rad.slice(2).trim();continue} if(!rad.trim()) continue;
    const [id,v,f,ny]=rad.split(' | '),t=ren(BANK[kurs].find(x=>x.id===id).t),i=t.indexOf(ny||v),j=t.indexOf(f);
    assert.ok(i>=0&&j>i,`${kurs} ${id}`); n++; }
  assert.ok(n>=65,`${n}`);
});
test('Fy1 3.849 och 4.707 räknas med de tal som står i frågan',()=>{
  const g=id=>BANK.fy1.find(q=>q.id===id);
  assert.ok(Math.abs(10.8/(9/2.5)-3)<1e-9); assert.match(ren(g('3.849').t),/Efter 2,5 s är farten 9,0 m\/s/);
  assert.match(ren(g('4.707').t),/en likadan bil med samma största drivkraft/);
});
