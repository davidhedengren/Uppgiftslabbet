// Omgång 189–190: "liter" rakt igenom i ett kort, och "Bestäm arean …" besvaras i en mening.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const rot=path.join(__dirname,'..');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(rot,f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const BANK={fy1:las('uppgifter'),ma1:las('uppgifterma1'),matf1:las('uppgiftermatf1'),mato1:las('uppgiftermato1'),mato2:las('uppgiftermato2')};
const ren=x=>(x||'').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const svar=s=>[...(s||'').matchAll(/<strong>Svar:<\/strong> ?([\s\S]*?)<\/p>/g)].map(m=>m[1].trim());

test('ett kort som skriver liter skriver inte också l',()=>{
  const fel=[];
  for(const [k,bank] of Object.entries(BANK)) for(const q of bank){ if(q.historisk) continue;
    const j=JSON.stringify([q.t,q.s,q.ledtrad,q.alternativ,q.spelDelar]).replace(/<svg.*?<\/svg>/g,' ').replace(/\\\\mu\\\\(?:mathrm|text)\{l\}/g,'');
    if(/liter/.test(j)&&(/\\\\(?:mathrm|text)\{ ?l\}/.test(j)||/\d[ \u00a0]l(?=[ .,?<=;:)/])/.test(j))) fel.push(`${k} ${q.id}`); }
  assert.deepEqual(fel,[]);
});
test('"Bestäm arean/volymen/avståndet/hastigheten" besvaras inte med ett ensamt tal',()=>{
  const fel=[];
  for(const [k,bank] of Object.entries(BANK)){ if(k==='fy1') continue; for(const q of bank){ if(q.historisk||q.alternativ||q.spelDelar?.length) continue;
    const s=svar(q.s); if(s.length!==1||!/^(?:[Cc]irka )?(?:\\\()?[-−]?[\d\\]/.test(s[0])||/=|\\approx\d.*\\\).*och/.test(s[0])||/^\\\([A-Za-z\\]*[A-Za-z]\\approx/.test(s[0])) continue;
    const fraga=ren(q.t).split(/(?<=[.?])\s+(?=[A-ZÅÄÖ])/).filter(m=>/^(Bestäm|Vad|Vilken|Vilket|Hur)/.test(m)).at(-1)||'';
    if(/^Bestäm (?:exakt )?(?:arean|volymen|avståndet|hypotenusan|hastigheten|medelhastigheten|sträckan(?! både))\b/.test(fraga)&&!/ och [a-z]+(?:en|et|n)\b/.test(fraga)) fel.push(`${k} ${q.id}: ${fraga.slice(0,60)} → ${s[0]}`); } }
  assert.deepEqual(fel,[]);
});
test('raderna i listan ligger i bankerna',()=>{
  let kurs='',n=0;
  for(const rad of fs.readFileSync(path.join(__dirname,'svar-namnger-storheten-2026-12-24.txt'),'utf8').split(/\r?\n/)){
    if(rad.startsWith('# ')){kurs=rad.slice(2).trim();continue} if(!rad.trim()) continue;
    const [id,ny]=rad.split(' | '),m=id.match(/^([\d.]+)([a-z]?)$/),q=BANK[kurs].find(x=>x.id===m[1]);
    assert.equal(svar(q.s)[m[2]?m[2].charCodeAt(0)-97:0],ny,`${kurs} ${id}`); n++; }
  assert.ok(n>140);
});
