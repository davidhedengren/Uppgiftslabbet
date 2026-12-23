// Kvalitetslyftet omgång 54: svarsformen står i kgInstruktion, uträkningen till a) står under a) och alla felalternativ har en kommentar.
const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');
const bank=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f),'utf8'))(w);return Object.values(w)[0]};
const B={fy1:bank('uppgifter.js'),fy2:bank('uppgifter2.js'),ma1:bank('uppgifterma1.js'),matf1:bank('uppgiftermatf1.js'),mato1:bank('uppgiftermato1.js'),mato2:bank('uppgiftermato2.js')};
const fragor=q=>[q.t,q.spelIntro,...(q.spelDelar||[]).flatMap(d=>[d.t,d.fraga])].filter(Boolean).join(' ').replace(/<svg[\s\S]*?<\/svg>/g,'').replace(/<[^>]+>/g,' ');
test('ingen fråga i Ma3c, Ma4, Matf1 eller Fy2 ber om ett visst antal decimaler',()=>{
  // figurer och tabeller med avrundade värden, och frågor där avrundningen är själva saken
  const ok=new Set(['mato1 2.1275','mato2 1.149','mato2 2.628']);
  for(const k of ['fy2','matf1','mato1','mato2'])for(const q of B[k])if(!ok.has(`${k} ${q.id}`))assert.doesNotMatch(fragor(q),/med (?:en|två|tre|fyra) decimal|avrunda(?:d|t) till|Svara i (?:meter|kilometer)/,`${k} ${q.id}`)});
test('instruktionen finns kvar på kort och delar',()=>{const g=id=>B.mato1.find(q=>q.id===id);
  for(const id of ['3.426','3.461','3.467','3.503','3.580'])assert.equal(g(id).kgInstruktion,'Avrunda till tre decimaler.',id);
  for(const [id,e,m] of [['3.466','b',/tre/],['3.470','b',/tre/],['2.782','b',/en decimal/],['2.784','a',/fyra/],['2.785','c',/två/],['2.786','a',/fyra/],['2.787','a',/fyra/],['2.787','b',/två/],['2.788','a',/fyra/],['2.788','b',/två/],['2.789','a',/fyra/],['2.797','a',/fyra/],['2.798','a',/två/],['2.799','a',/fyra/]])
    assert.match(g(id).spelDelar.find(d=>d.etikett===e).kgInstruktion,m,id+e);
  const simpson=(f,a,b,n=2000)=>{const h=(b-a)/n;let s=f(a)+f(b);for(let i=1;i<n;i++)s+=f(a+i*h)*(i%2?4:2);return s*h/3};
  assert.equal(g('3.581').rättSvar,+simpson(x=>Math.sqrt(x*x+1),1,4).toFixed(3));assert.match(g('3.581').t,/\\int_\{1\}\^\{4\}/);assert.match(g('3.581').s,/8,146/)});
test('uträkningen till a) står under a)',()=>{for(const [k,L] of Object.entries(B))for(const q of L)assert.doesNotMatch(q.s||'',/<span class="facit-mark">a\)<\/span><div class="facit-arbete"><p class="facit-svar">[\s\S]*?<\/p><\/div><\/div><div class="facit-del"><span class="facit-mark">b\)<\/span><div class="facit-arbete"><ol/,`${k} ${q.id}`)});
test('alla felalternativ har en förklaring',()=>{for(const [k,L] of Object.entries(B))for(const q of L)if(!q.historisk&&q.spel!==false)for(const o of [q,...(q.spelDelar||[])])for(const a of o.alternativ||[])assert.ok(a.ratt||a.kommentar||a.miss,`${k} ${q.id}: ${a.txt}`)});
