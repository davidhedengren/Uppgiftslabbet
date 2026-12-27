'use strict';
// AI-banken 2026-12-01 (tools/bygg-ai-agenter-miljoer-2026-12-01.py): området Agenter och miljöer (0.01–0.44) först
// i kapitel 2, som sedan samma dag rymmer agenter, miljöer och alla sökalgoritmer (kapitel 3 är maskininlärning).
// Testet kontrollerar strukturen, självrättningen och att varje miljö klassas lika överallt där den förekommer.
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterai.js','utf8')+fs.readFileSync('strukturai.js','utf8'),c);
const bank=c.window.BANKAI,q=id=>bank.find(u=>u.id===id),am=bank.filter(u=>u.omr==='agenter_miljoer');
const ren=h=>String(h).replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const same=(x,y,m)=>a.equal(JSON.stringify(x),JSON.stringify(y),m);
const PAR={'Fullt observerbar':'OBS','Delvis observerbar':'OBS','Deterministisk':'DET','Stokastisk':'DET','Episodisk':'EPI',
 'Sekventiell':'EPI','Statisk':'STA','Dynamisk':'STA','Diskret':'DIS','Kontinuerlig':'DIS','En agent':'AGE','Flera agenter':'AGE'};
const PLURAL={stokastiska:'Stokastisk',deterministiska:'Deterministisk',dynamiska:'Dynamisk',statiska:'Statisk',
 'delvis observerbara':'Delvis observerbar','fullt observerbara':'Fullt observerbar',episodiska:'Episodisk',
 sekventiella:'Sekventiell',kontinuerliga:'Kontinuerlig',diskreta:'Diskret'};

test('struktur: 44 uppgifter i två delmoment, först i kapitel 2',()=>{
 a.equal(am.length,44);same(am.map(u=>u.id),Array.from({length:44},(_,i)=>'0.'+String(i+1).padStart(2,'0')));
 same(c.window.KAPNAMNAI,{1:'AI:s historia och data',2:'Agenter, miljöer och sökalgoritmer',3:'Maskininlärning'});
 a.equal(Object.keys(c.window.OMRAI[2])[0],'agenter_miljoer');a.equal(c.window.OMRAI[2].agenter_miljoer,'Agenter och miljöer');
 a.equal(bank.find(u=>u.kap===2).id,'0.01');// Sökproblem och val av algoritm (0.45–0.67) ligger mellan området och Köer och stackar (2026-12-01).
 a.ok(bank.filter(u=>u.kap===2).findIndex(u=>u.id==='0.45')===44&&bank.filter(u=>u.kap===2).findIndex(u=>u.id==='1.01')>44,'området ligger före Oinformerad sökning');
 const fam={};for(const u of am){a.equal(u.kap,2);(fam[u.familj]??=[]).push(u.id);}
 same(Object.keys(fam),['Algoritmer och agenter','Miljöns egenskaper']);a.equal(fam['Algoritmer och agenter'].length,10);
 for(const ids of Object.values(fam))a.ok(ids.length>=8);
 // Kapitlet handlar inte om PEAS eller prestationsmått (användaren 2026-12-01).
 a.doesNotMatch(JSON.stringify(am),/PEAS|[Pp]restationsm/);
});

test('självrättande delkort och öppna frågor på papper',()=>{
 for(const u of am){a.equal(u.svarstyp,'flera_delar');a.equal(u.visaSomDelkort===true,u.spelDelar.length===1,u.id);
  same(u.rättSvar,u.spelDelar.map(d=>d.rättSvar),u.id);a.doesNotMatch(u.t,/ul-alt|Välj alla/,u.id);
  for(const d of u.spelDelar){a.ok(u.t.includes(`<p>${u.spelDelar.length>1?d.etikett+') ':''}`),u.id);
   a.match(d.s,/<p class="facit-svar"><strong>Svar:<\/strong>/);a.ok(u.s.includes(d.s.match(/<ol class="facit-steglista"[\s\S]*?<\/ol>/)[0]),u.id+d.etikett);
   if(d.svarstyp==='alternativ'){const r=d.alternativ.filter(x=>x.ratt).map(x=>x.txt);same(d.rättSvar,r.length>1?r:r[0],u.id+d.etikett);
    a.equal(r.length>1,/Välj alla som stämmer/.test(d.fraga),u.id+d.etikett);a.ok(d.alternativ.every(x=>x.txt.length>1&&x.kommentar.length>15),u.id);
    for(const x of d.alternativ)a.ok(d.s.includes(`<strong>${x.txt.replace(/\.$/,'')}:</strong> ${x.kommentar}`),u.id+d.etikett);}
   else if(d.svarFormat==='namnmangd'){const bok=[...ren(u.spelIntro).matchAll(/\b([A-F])\. /g)].map(m=>m[1]);
    for(const x of d.rättSvar.split(', '))a.ok(bok.includes(x),u.id+d.etikett+' '+x);}
   else{a.equal(d.svarstyp,'flera_delar');a.equal(d.rättSvar.length,4);same([...d.rättSvar].sort(),['A','B','C','D'],u.id+' varje bokstav en gång');
    same(d.svarFormat,['namnordning','namnordning','namnordning','namnordning']);same(d.svarEtiketter,['1','2','3','4']);}}}
 const delar=am.flatMap(u=>u.spelDelar),E=delar.filter(d=>d.niva==='E').length;
 a.ok(E/delar.length>=0.8,'mängdträning: minst 80 % E');a.ok(delar.some(d=>d.niva==='C')&&delar.some(d=>d.niva==='A'));
});

test('varje miljö klassas lika i scenariot och i listorna',()=>{
 const kart={}; // miljöns text -> {egenskap: värde}
 const sätt=(text,v,id)=>{const k=PAR[v];a.ok(k,id+' '+v);(kart[text]??={});if(kart[text][k])a.equal(kart[text][k],v,id+' '+text);kart[text][k]=v;};
 for(const u of am.filter(u=>u.spelDelar.every(d=>typeof d.rättSvar==='string'&&PAR[d.rättSvar])&&u.spelIntro.split('<p>').length===2))
  for(const d of u.spelDelar)sätt(ren(u.spelIntro),d.rättSvar,u.id);
 a.equal(Object.keys(kart).length,16,'16 scenarier');
 let listor=0;
 for(const u of am.filter(u=>u.spelDelar.some(d=>d.svarFormat==='namnmangd'))){listor++;
  const miljoer=Object.fromEntries([...u.spelIntro.matchAll(/<p><strong>([A-F])\.<\/strong> (.*?)<\/p>/g)].map(m=>[m[1],m[2]]));a.equal(Object.keys(miljoer).length,6);
  for(const d of u.spelDelar){const f=ren(d.fraga),m=f.match(/är (.+)\?$/),v=m?PLURAL[m[1]]:'Flera agenter';a.ok(v,u.id+' '+f);
   const ja=d.rättSvar.split(', ');for(const [b,t] of Object.entries(miljoer)){const motsats=Object.keys(PAR).find(x=>PAR[x]===PAR[v]&&x!==v);sätt(t,ja.includes(b)?v:motsats,u.id+d.etikett);}}}
 a.equal(listor,6);
 // Facit i listorna förklarar varje miljö.
 for(const u of am.filter(u=>u.spelDelar.some(d=>d.svarFormat==='namnmangd')))for(const d of u.spelDelar)a.equal((d.s.match(/facit-rubrik/g)||[]).length,6,u.id);
});

test('ihopparning och jämförelser',()=>{
 const par=am.filter(u=>u.spelDelar[0].svarFormat?.[0]==='namnordning');a.equal(par.length,5);
 for(const u of par){const d=u.spelDelar[0];a.equal((d.s.match(/facit-rubrik/g)||[]).length,4,u.id);a.match(ren(u.t),/Para ihop/);}
 const jmf=am.filter(u=>/Miljö 1:/.test(u.spelIntro));a.equal(jmf.length,4);
 for(const u of jmf){const d=u.spelDelar[0];a.equal(d.niva,'C');a.match(ren(u.t),/Motivera\.$/);a.equal(d.alternativ.length,4);}
 same(q('0.42').spelDelar[0].rättSvar,['Fullt observerbar','Deterministisk','Statisk']);
});
