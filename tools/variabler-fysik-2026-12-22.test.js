const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=(f,b)=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return (w[b].uppgifter||w[b]).filter(q=>!q.historisk)};
const FY1=las('uppgifter','BANK'),FY2=las('uppgifter2','BANK2'),M=las('uppgiftermatf1','BANKMATF1');
const SKIP=/^(id|omr|kap|typ|svarEnhet|svarFormat|svarEtiketter|etikett|rättSvar|txt|kgInstruktion|tolerans|famil)/;
const ga=(o,f)=>{if(typeof o==='string')f(o);else if(o&&typeof o==='object')for(const k in o)if(Array.isArray(o)||!SKIP.test(k))ga(o[k],f)};
const ren=s=>s.replace(/<svg[\s\S]*?<\/svg>|<table[\s\S]*?<\/table>|<code[\s\S]*?<\/code>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g,'⟦⟧').replace(/<[^>]+>/g,'|').replace(/ |&nbsp;/g,' ');
// Omgång 44 (2026-12-22): en variabel i löpande text skrivs som matematik, "massan \(m\)", aldrig "massan m".
test('Storhet följd av sin beteckning står som matematik i Fy1 och Fy2',()=>{
  const r=/(?<![\wåäö])(?:[Mm]assan|[Ff]arten|[Hh]astigheten|[Ss]träckan|[Hh]öjden|[Rr]adien|[Vv]inkeln|[Kk]raften|[Ff]riktionstalet|[Aa]vståndet|[Ll]ängden|[Vv]olymen|[Dd]ensiteten|[Ss]trömmen|[Rr]esistansen) (?:\d?[a-hj-zαβθμρλφω][₀-₉]?|[FGLMUVx][₀-₉]?|R)(?=[ .,?]|$)(?! ?[=≈<>])/g,fel=[];
  for(const [n,B] of [['fy1',FY1],['fy2',FY2]])for(const q of B)ga(q,s=>{for(const m of ren(s).matchAll(r))fel.push(n+' '+q.id+' '+m[0])});
  assert.deepEqual([...new Set(fel)],[]);
});
test('Uppmaningar som "Bestäm k" har variabeln som matematik',()=>{
  const fel=[];
  for(const [n,B] of [['fy1',FY1],['fy2',FY2]])for(const q of B)ga(q,s=>{for(const m of ren(s).matchAll(/(?<![\wåäö])(?:Bestäm|Beräkna|Lös ut|Ta fram|Låt|Kalla) (?:[a-hj-zαβθμρλφωτ]|[FIv][₀-₉])[₀-₉]?(?=[ .,?|]|$)/g))fel.push(n+' '+q.id+' '+m[0])});
  assert.deepEqual([...new Set(fel)],[]);
});
test('Enheter och ord blev inte matematik',()=>{
  const fel=[];
  for(const [n,B] of [['fy1',FY1],['fy2',FY2]])for(const q of B)ga(q,s=>{if(/\\\(i\\\)/.test(s))fel.push(n+' '+q.id+' i');if(/\\\([\d{},.\\cdot^-]*\\\) \\\([mJNWs]\\\)(?=[ ,.])/.test(s))fel.push(n+' '+q.id+' enhet')});
  assert.deepEqual([...new Set(fel)],[]);
});
test('En fråga utan deluppgifter står inte i en lista med en punkt',()=>{
  const fel=[];
  for(const [n,B] of [['fy1',FY1],['fy2',FY2],['matf1',M]])for(const q of B){const l=[...q.t.matchAll(/<ol[^>]*>([\s\S]*?)<\/ol>/g)];if(l.length===1&&(l[0][1].match(/<li/g)||[]).length===1)fel.push(n+' '+q.id)}
  assert.deepEqual(fel,[]);
});
test('Räkningen går vidare med det värde som facit tog fram',()=>{
  const a=FY1.find(q=>q.id==='4.583'),b=FY2.find(q=>q.id==='4.486');
  assert.match(a.s,/-0\{,\}112\\cos15/);assert.match(JSON.stringify(a.spelDelar[2]),/Glidfriktionstalet är 0,112\./);
  const rad=Math.PI/12;assert.ok(Math.abs(9.82*(Math.sin(rad)-.112*Math.cos(rad))-1.48)<.005);
  assert.match(b.s,/2\\cdot3\{,\}934/);assert.ok(Math.abs(Math.sqrt(2*3.934e-19/.5e-15)-.040)<.0005);
});
