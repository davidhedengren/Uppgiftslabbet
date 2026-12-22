const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=(f,b)=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return (w[b].uppgifter||w[b]).filter(q=>!q.historisk)};
const B={ma1:las('uppgifterma1','BANKMA1'),matf1:las('uppgiftermatf1','BANKMATF1'),mato1:las('uppgiftermato1','BANKMATO1'),mato2:las('uppgiftermato2','BANKMATO2')};
const SKIP=/^(id|omr|kap|typ|svarEnhet|svarFormat|svarEtiketter|etikett|rättSvar|kgInstruktion|tolerans|famil)/;
const ga=(o,f)=>{if(typeof o==='string')f(o);else if(o&&typeof o==='object')for(const k in o)if(Array.isArray(o)||!SKIP.test(k))ga(o[k],f)};
const klam=(x,i)=>{let n=0;for(;i<x.length;i++){if(x[i]==='{')n++;else if(x[i]==='}'&&--n===0)return i+1}return x.length};
const rensa=x=>{x=x.replace(/\\(?:mathrm|text|operatorname)\s*\{[^{}]*\}(?:\^\{?\d\}?)?/g,'¤').replace(/¤\/¤/g,'¤').replace(/\\Big\//g,'');for(const r of [/[\^_]\{/,/\\[dt]?frac\s*(?:\d|\\[a-z]+)?\s*\{/])for(let m;(m=r.exec(x));){const a=m.index+m[0].length-1;let e=klam(x,a);if(/frac/.test(m[0])&&x[e]==='{')e=klam(x,e);x=x.slice(0,m.index)+'¤'+x.slice(e)}return x.replace(/^0\/0$|\(?(?:m\/s|km\/h)\)?/g,'')};
const utan=s=>s.replace(/<svg[\s\S]*?<\/svg>|<table[\s\S]*?<\/table>|<code[\s\S]*?<\/code>|<pre[\s\S]*?<\/pre>/g,'');
// Omgång 46 (2026-12-22): bråk i formlerna har bråkstreck. Kvar med snedstreck: exponenter, bråk i bråk, enheter och "0/0".
test('Formler i Ma1, Matf1, Ma3c och Ma4 har bråkstreck, inte snedstreck',()=>{
  const fel=[];
  for(const [k,b] of Object.entries(B))for(const q of b)ga(q,s=>{for(const m of utan(s).matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g))if(rensa(m[1]??m[2]).replace(/\\\w+/g,'').includes('/'))fel.push(k+' '+q.id+' '+(m[1]??m[2]))});
  assert.deepEqual([...new Set(fel)],[]);
});
test('Funktionsvärden behåller parentesen runt bråket',()=>{
  const fel=[];
  for(const [k,b] of Object.entries(B))for(const q of b)ga(q,s=>{for(const m of utan(s).matchAll(/(?<![A-Za-z\\])[FGIfgh](?:'|\^\{\\prime\})*\\d?frac\{\d*\\pi\}/g))fel.push(k+' '+q.id+' '+m[0])});
  assert.deepEqual([...new Set(fel)],[]);
});
test('rättSvar stämmer fortfarande med ett svarsalternativ',()=>{
  const fel=[];
  for(const [k,b] of Object.entries(B))for(const q of b){if(!q.alternativ||typeof q.rättSvar!=='string')continue;const r=q.alternativ.filter(a=>a.ratt).map(a=>a.txt);if(/\\\(/.test(q.rättSvar)&&!r.includes(q.rättSvar))fel.push(k+' '+q.id)}
  assert.deepEqual(fel,[]);
});
