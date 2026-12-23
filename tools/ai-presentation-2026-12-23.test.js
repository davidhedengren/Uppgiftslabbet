'use strict';
// AI-banken 2026-12-23 (tools/bygg-ai-presentation-2026-12-23.py): uppgifter som följer lärarens presentation om
// sökalgoritmer, 1.130–1.135 och 2.218. Träden läses ur figurernas titel och söks igen här, med barnen inlagda från
// vänster till höger som i presentationen, så att DFS med stack tar höger gren först.
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterai.js','utf8'),c);
const bank=c.window.BANKAI,q=id=>bank.find(u=>u.id===id),del=(id,et)=>q(id).spelDelar.find(d=>d.etikett===et);
const IDS=['1.130','1.131','1.132','1.133','1.134','1.135','2.218'];
const ratt=d=>d.alternativ.filter(x=>x.ratt).map(x=>x.txt)[0];
const lst=d=>d.rättSvar.split(', ');
const ren=x=>x.replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();

function trad(id){
  const t=q(id).t.match(/<title>([^<]*)<\/title>/)[1],barn={};
  for(const m of t.matchAll(/([A-Z]) har ([A-Z](?:, [A-Z])*(?: och [A-Z])?)(?=[.,])/g))barn[m[1]]=m[2].split(/, | och /);
  const start=t.match(/med ([A-Z]) överst/)[1],m=t.match(/Måle[tn] är ([^.]*)\./);
  return {barn,start,mal:m?m[1].split(/, | och /):[]};
}
function bfs({barn,start,mal}){const k=[start],ut=[],far={[start]:null};let max=1;
  while(k.length){const n=k.shift();ut.push(n);if(mal.includes(n))break;for(const b of barn[n]||[]){far[b]=n;k.push(b);}max=Math.max(max,k.length);}
  return {ut,k,far,max};}
function dfs({barn,start,mal},hoger=true){const s=[start],ut=[],far={[start]:null},inlagd={};let max=1;
  while(s.length){const n=s.pop();ut.push(n);if(mal.includes(n))break;const bs=barn[n]||[];
    for(const b of hoger?bs:[...bs].reverse()){far[b]=n;inlagd[b]=ut.length;s.push(b);}max=Math.max(max,s.length);}
  return {ut,s,far,max,inlagd};}
const vag=(far,m)=>{const v=[m];while(far[v[0]])v.unshift(far[v[0]]);return v;};

test('struktur: sju uppgifter, områden, nivåer och papperstext',()=>{
  const U=IDS.map(q),D=U.flatMap(u=>u.spelDelar);a.equal(D.length,22);
  const n={E:0,C:0,A:0};for(const d of D)n[d.niva]++;a.deepEqual({...n},{E:18,C:4,A:0});
  a.deepEqual(U.map(u=>u.omr),['bfs','dfs','dfs','dfs','bfs','dfs','prioritetsko']);
  for(const u of U){a.ok(ren(u.t).length<=540,u.id);a.ok((u.t.match(/Motivera/g)||[]).length<=1,u.id);
    a.doesNotMatch(u.t+u.s,/pop\(|Python|def /,u.id);
    if(u.id!=='2.218')a.match(u.t,/Barnen läggs in från vänster till höger\./,u.id);
    for(const d of u.spelDelar){a.equal(d.traningsniva<=2,d.niva==='E',u.id+d.etikett);a.ok(d.ledtrad.length>20);
      if(d.svarstyp==='alternativ')a.ok(d.alternativ.every(x=>x.txt.length>1&&x.kommentar.length>15),u.id+d.etikett);}}
  // papperstexten avslöjar inte vilket mål som hittas
  a.doesNotMatch(ren(q('1.131').t),/hittar Q|inte P/);a.doesNotMatch(ren(q('1.134').t),/hittar BFS Q|Q tas ut/);
});

test('BFS: målet upptäcks före uttaget, och lösningen med minst antal drag',()=>{
  const t=trad('1.130'),r=bfs(t);
  a.equal(ratt(del('1.130','a')),'Gömstället '+r.far.M);a.equal(del('1.130','b').rättSvar,r.ut.length);
  a.deepEqual(lst(del('1.130','c')).sort(),[...r.k].sort());a.match(ratt(del('1.130','d')),/först när noden tas ut/);
  a.ok(r.ut.indexOf('M')-r.ut.indexOf(r.far.M)>1,'M väntar i kön');
  const p=trad('1.134'),b=bfs(p),fund=b.ut.at(-1);
  a.deepEqual(lst(del('1.134','a')),b.ut);a.equal(del('1.134','b').rättSvar,vag(b.far,fund).length-1);
  a.ok(b.k.includes('P')&&fund==='Q');a.match(ratt(del('1.134','c')),/^Nej, BFS tar ut alla/);
});

test('DFS: höger gren först, två mål, minne och målet längst ned i stacken',()=>{
  const t=trad('1.131'),d=dfs(t),fund=d.ut.at(-1);
  a.equal(ratt(del('1.131','a')),'Utgången '+fund);a.deepEqual(lst(del('1.131','b')),vag(d.far,fund));
  a.ok(vag(d.far,fund).length>2&&t.barn[t.start].includes('P'));a.match(ratt(del('1.131','c')),/inte alltid den kortaste/);
  const m=trad('1.132'),h=dfs(m),v=dfs(m,false);
  a.equal(ratt(del('1.132','a')),'Mappen '+h.ut[1]);a.deepEqual(lst(del('1.132','b')),h.ut);
  a.equal(del('1.132','c').rättSvar,h.ut.length-v.ut.length);
  const l=trad('1.133'),lb=bfs(l),ld=dfs(l);
  a.deepEqual(lst(del('1.133','a')),lb.ut);a.deepEqual(lst(del('1.133','b')),ld.ut);
  a.ok(lb.max>ld.max);a.equal(ratt(del('1.133','c')),`BFS, med ${lb.max} sidor`);
  const n=trad('1.135'),nd=dfs(n);
  a.deepEqual(lst(del('1.135','b')),nd.ut);a.equal(ratt(del('1.135','a')),'När '+nd.ut[nd.inlagd.M-1]+' tas ut');
  a.equal(del('1.135','c').rättSvar,nd.ut.length-1-nd.inlagd.M);
});

test('tre sorters köer med samma in- och uttag (2.218)',()=>{
  const t=ren(q('2.218').t),jobb=[...t.matchAll(/([A-E]) \((\d)\)/g)].map(m=>[m[1],+m[2]]);
  a.equal(jobb.length,5);
  const sekv=[...jobb.slice(0,3).map(j=>['in',...j]),['ut'],...jobb.slice(3).map(j=>['in',...j]),['ut'],['ut'],['ut'],['ut']];
  const kor=typ=>{const k=[],ut=[];for(const x of sekv){if(x[0]==='in'){k.push([x[1],x[2]]);continue;}
    let i=typ==='fifo'?0:typ==='stack'?k.length-1:k.reduce((b,y,j)=>y[1]<k[b][1]?j:b,0);ut.push(k.splice(i,1)[0][0]);}return ut;};
  a.deepEqual(lst(del('2.218','a')),kor('fifo'));a.deepEqual(lst(del('2.218','b')),kor('stack'));a.deepEqual(lst(del('2.218','c')),kor('prio'));
});
