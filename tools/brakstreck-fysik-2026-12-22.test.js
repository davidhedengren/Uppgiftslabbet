const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=(f,b)=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return (w[b].uppgifter||w[b]).filter(q=>!q.historisk)};
const B={fy1:las('uppgifter','BANK'),fy2:las('uppgifter2','BANK2')};
// Tar bort allt som får innehålla snedstreck: enheter, exponenter, index och bråk inne i bråk.
const klam=(x,i)=>{let n=0;for(;i<x.length;i++){if(x[i]==='{')n++;else if(x[i]==='}'&&--n===0)return i+1}return x.length};
const rensa=x=>{x=x.replace(/\\(?:mathrm|text|operatorname)\s*\{[^{}]*\}/g,'¤');for(const r of [/[\^_]\{/,/\\[dt]?frac\{/])for(let m;(m=r.exec(x));){const a=m.index+m[0].length-1;let e=klam(x,a);if(/frac/.test(m[0])&&x[e]==='{')e=klam(x,e);x=x.slice(0,m.index)+'¤'+x.slice(e)}return x};
const facit=q=>[q.s,...(q.spelDelar||[]).map(d=>d.s)].filter(Boolean).map(s=>s.replace(/<svg[\s\S]*?<\/svg>|<table[\s\S]*?<\/table>|<code[\s\S]*?<\/code>/g,''));
// Omgång 45 (2026-12-22): fysikfaciten skriver bråk med bråkstreck i rubriker, räknerader och svar.
test('Räknerader i fysikfacit har bråkstreck, inte snedstreck',()=>{
  const fel=[];
  for(const [k,b] of Object.entries(B))for(const q of b)for(const s of facit(q))for(const m of s.matchAll(/\\\[([\s\S]*?)\\\]/g))if(rensa(m[1]).includes('/'))fel.push(k+' '+q.id+' '+m[1]);
  assert.deepEqual([...new Set(fel)],[]);
});
test('Rubriker och svarsrader i fysikfacit har bråkstreck, inte snedstreck',()=>{
  const fel=[];
  for(const [k,b] of Object.entries(B))for(const q of b)for(const s of facit(q))for(const p of s.matchAll(/<p class="facit-(?:rubrik|svar)">([\s\S]*?)<\/p>/g))for(const m of p[1].matchAll(/\\\(([\s\S]*?)\\\)/g))if(rensa(m[1]).includes('/'))fel.push(k+' '+q.id+' '+m[1]);
  assert.deepEqual([...new Set(fel)],[]);
});
test('Inga bråk har fått onödiga parenteser i täljare eller nämnare',()=>{
  const fel=[];
  for(const [k,b] of Object.entries(B))for(const q of b)for(const s of facit(q))for(const m of s.matchAll(/\\d?frac\{\(([^(){}]*)\)\}|\\d?frac\{[^{}]*\}\{\(([^(){}]*)\)\}/g))fel.push(k+' '+q.id+' '+m[0]);
  assert.deepEqual([...new Set(fel)],[]);
});
