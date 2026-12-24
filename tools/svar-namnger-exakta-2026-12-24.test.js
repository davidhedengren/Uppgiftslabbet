// Omgång 185–186: även exakta svar säger vad som är uträknat, och frågorna om enhetscirkeln börjar med "En punkt".
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const rot=path.join(__dirname,'..');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(rot,f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const BANK={ma1:las('uppgifterma1'),matf1:las('uppgiftermatf1'),mato1:las('uppgiftermato1'),mato2:las('uppgiftermato2')};
const ren=x=>(x||'').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const svar=s=>[...(s||'').matchAll(/<strong>Svar:<\/strong> ?([\s\S]*?)<\/p>/g)].map(m=>m[1].trim());

test('vektorer, punkter, vinklar, areor och volymer står inte som ensamma formler i svaret',()=>{
  const fel=[];
  for(const [k,bank] of Object.entries(BANK)) for(const q of bank){
    if(q.historisk||q.alternativ||q.spelDelar?.length||/<li>/.test(q.t)) continue;
    const s=svar(q.s); if(s.length!==1||!/^\\\((?:(?!\\\)|=|\\approx).)*\\\)[^a-zåäö]*(?:areaenheter|volymenheter|a\.e|c?m[²³]?|rad)?\.?$/.test(s[0])) continue;
    const fraga=ren(q.t).split(/(?<=[.?])\s+(?=[A-ZÅÄÖ])/).filter(m=>/^(Bestäm|Vilken|Hur)/.test(m)).at(-1)||'';
    if(/^Hur många|Vilke[nt] av|värden på|för vilka/.test(fraga)||/\+C|\\le/.test(s[0])) continue;
    if(/skärningspunkt|tangeringspunkt|mittpunkt|Vilken vektor|vektorn |esultant|argument|perioden|sektorvinkel|vinkeln|\b[Aa]rea|\b[Vv]olym|\\vec|\\overrightarrow|\\(?:sin|cos|tan)/.test(fraga)) fel.push(`${k} ${q.id}: ${s[0]}`);
  }
  assert.deepEqual(fel,[]);
});

test('de namngivna exakta svaren ligger i bankerna',()=>{
  let kurs='',n=0;
  for(const rad of fs.readFileSync(path.join(__dirname,'svar-namnger-exakta-2026-12-24.txt'),'utf8').split(/\r?\n/)){
    if(rad.startsWith('# ')){kurs=rad.slice(2).trim();continue}
    if(!rad.trim()) continue;
    const [id,ny]=rad.split(' | '),m=id.match(/^([\d.]+)([a-z]?)$/),q=BANK[kurs].find(x=>x.id===m[1]);
    const nr=m[2]?m[2].charCodeAt(0)-97:0;
    assert.equal(svar(q.s)[nr]?.replace(/\.$/,""),ny.replace(/\.$/,""),`${kurs} ${id}`); n++;
    if(m[2]){const d=(q.spelDelar||[]).find(x=>x.etikett.startsWith(m[2])); if(d&&svar(d.s).length===1) assert.equal(svar(d.s)[0].replace(/\.$/,""),ny.replace(/\.$/,""),`${kurs} ${id} (del)`);}
  }
  assert.ok(n>250);
});

test('Ma4 1.417–1.419: punkten presenteras innan den kallas punkten',()=>{
  for(const id of ['1.417','1.418','1.419']) assert.match(ren(BANK.mato2.find(q=>q.id===id).t),/^En punkt på enhetscirkeln motsvarar/);
});
