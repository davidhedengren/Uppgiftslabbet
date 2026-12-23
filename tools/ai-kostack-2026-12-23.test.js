'use strict';
// AI-banken 2026-12-23 (tools/bygg-ai-kostack-2026-12-23.py): påfyllnad i Köer och stackar, 1.120–1.129.
// Kön och stacken simuleras här ur uppgiftstexterna och figurerna, och svaren jämförs med rättSvar.
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterai.js','utf8'),c);
const bank=c.window.BANKAI,q=id=>bank.find(u=>u.id===id),del=(id,et)=>q(id).spelDelar.find(d=>d.etikett===et);
const IDS=Array.from({length:10},(_,i)=>'1.'+(120+i));
const ratt=d=>d.alternativ.filter(x=>x.ratt).map(x=>x.txt)[0];
const ren=x=>x.replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<table[\s\S]*?<\/table>/g,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const stack=(s,ops)=>{s=[...s];const ut=[];for(const o of ops)o==='-'?ut.push(s.pop()):s.push(o);return {ut,s};};
const ko=(k,ops)=>{k=[...k];const ut=[];for(const o of ops)o==='-'?ut.push(k.shift()):k.push(o);return {ut,k};};
const figur=(id,typ)=>[...q(id).spelIntro.matchAll(/<title>([^<]*)<\/title>/g)].map(m=>m[1]).find(t=>t.startsWith(typ));
const noder=t=>t.match(/(?:^|\s)([A-Z](?:, [A-Z])*(?: och [A-Z])?)(?=[\s.,])/)[1].split(/, | och /);

test('struktur: tio uppgifter i Köer och stackar, mest E och två A-delar',()=>{
  const U=IDS.map(q),D=U.flatMap(u=>u.spelDelar);
  a.equal(D.length,30);
  const n={E:0,C:0,A:0};for(const d of D)n[d.niva]++;a.deepEqual({...n},{E:24,C:4,A:2});
  for(const u of U){a.equal(u.omr,'ko_stack',u.id);a.ok(ren(u.t).length<=540,u.id);
    a.ok((u.t.match(/Motivera/g)||[]).length<=1,u.id);
    for(const d of u.spelDelar){a.equal(d.traningsniva<=2,d.niva==='E',u.id+d.etikett);a.equal(d.niva==='A',d.traningsniva===4);
      a.ok(d.ledtrad.length>20,u.id+d.etikett);
      if(d.svarstyp==='alternativ')a.ok(d.alternativ.every(x=>x.txt.length>1&&x.kommentar.length>15),u.id+d.etikett);}}
  a.ok(['1.124c','1.127c'].every(k=>del(k.slice(0,5),k[5]).niva==='A'));
});

test('stackar: pannkakor, ord, parenteser, webbläsare och budbil',()=>{
  const p0=noder(figur('1.120','Tallrik')),r1=stack(p0,['-']);
  a.equal(ratt(del('1.120','a')),'Pannkaka '+r1.ut[0]);
  const r2=stack(r1.s,['E','-','-']);a.equal(del('1.120','b').rättSvar,r2.ut.join(', '));
  a.equal(ratt(del('1.120','c')),'Pannkaka '+r2.s[0]);
  const vänd=w=>stack([...w],[...w].map(()=>'-')).ut.join('');
  a.equal(ratt(del('1.123','a')),vänd('ROBOT'));
  a.deepEqual(['KAJAK','ROBOT','STACK'].filter(w=>vänd(w)===w),[ratt(del('1.123','b'))]);
  a.equal(ratt(del('1.123','c')),ko([...'ROBOT'],[...'ROBOT'].map(()=>'-')).ut.join(''));
  // parenteser: stacken efter tre tecken och var felet hittas
  const kontroll=s=>{const st=[],par={')':'(',']':'['};for(let i=0;i<s.length;i++){const t=s[i];
    if('(['.includes(t))st.push(t);else if(st.pop()!==par[t])return {fel:i+1,st};}return {fel:null,st};};
  a.ok(ratt(del('1.124','a')).endsWith(kontroll('([(').st.at(-1)));
  a.equal(kontroll('([)]').fel,3);a.match(ratt(del('1.124','b')),/tredje/);a.equal(kontroll('([()])').fel,null);
  // webbläsaren
  let bak=[],fram=[],visas=null;for(const s of 'ABCD'){if(visas)bak.push(visas);visas=s;fram=[];}
  a.equal(del('1.125','a').rättSvar,bak.join(', '));
  for(let i=0;i<2;i++){fram.push(visas);visas=bak.pop();}a.equal(ratt(del('1.125','b')),'Sidan '+visas);
  bak.push(visas);visas='E';fram=[];a.match(ratt(del('1.125','c')),/tom/);
  // budbilen: A:s paket ska ut först, alltså lastas sist
  const last=del('1.126','a').rättSvar.split(', ');a.deepEqual(stack(last,['-','-','-']).ut,['A','B','C']);
  a.equal(del('1.126','b').rättSvar,stack(['A','B','C'],[]).s.length-1);
});

test('köer: tennisrör, telefonkö, två stackar, BFS och DFS mitt i sökningen, kassakö',()=>{
  const rör=noder(figur('1.121','Rör'));
  a.equal(ratt(del('1.121','a')),'Bollen '+stack(rör,['-']).ut[0]);a.equal(ratt(del('1.121','b')),'Bollen '+ko(rör,['-']).ut[0]);
  // telefonkö: nummer 6, två besvaras, tre ringer
  a.equal(del('1.122','a').rättSvar,6-2);a.equal(del('1.122','b').rättSvar,6-2);a.equal(del('1.122','c').rättSvar,6-1);
  // två stackar
  const ops=['A','B','C','-','D','-','-','-'];let inn=[],ut=[],utt=[],först=null;
  for(const o of ops){if(o!=='-'){inn.push(o);continue;}if(!ut.length){while(inn.length)ut.push(inn.pop());först??=[...ut].reverse();}utt.push(ut.pop());}
  a.equal(del('1.127','a').rättSvar,först.join(', '));a.equal(del('1.127','b').rättSvar,utt.join(', '));
  a.deepEqual(utt,ko([],ops).ut);a.equal(ratt(del('1.127','c')),'En FIFO-kö');
  // mitt i sökningen
  const k0=noder(figur('1.128','FIFO-kö')),s0=noder(figur('1.128','Stack'));
  const b=ko(k0,['-','F','G']);a.equal(ratt(del('1.128','a')),'Noden '+b.ut[0]);a.equal(del('1.128','b').rättSvar,b.k.join(', '));
  a.equal(ratt(del('1.128','c')),'Noden '+stack(s0,['-','F','G','-']).ut[1]);
  // kassakön ur tabellen
  const rad=[...q('1.129').t.matchAll(/<tr><td[^>]*>(\d)<\/td><td[^>]*>(\d)<\/td><td[^>]*>(\d)<\/td><\/tr>/g)].map(m=>m.slice(1).map(Number));
  a.equal(rad.length,4);let kö=[],nr=0;const efter={},betj={};
  for(const [m,k,s] of rad){for(let i=0;i<k;i++)kö.push(++nr);betj[m]=kö.splice(0,s);efter[m]=kö.length;}
  a.equal(del('1.129','a').rättSvar,efter[2]);a.equal(del('1.129','b').rättSvar,betj[3][0]);a.equal(del('1.129','c').rättSvar,betj[4].at(-1));
});
