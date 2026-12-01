'use strict';
// AI-banken 2026-12-01 (tools/ai-speltrad-kortare-2026-12-01.py): spelträden (minimax och alfa–beta, kap 3 i banken)
// har samma korta text som kapitel 1. En kort mening om sökmetoden i stället för byggkedjans instruktionsmeningar,
// öppna frågor på papper (flervalen finns i Kunskapsgymmet) och ”Motivera.” på ja/nej-frågor.
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterai.js','utf8'),c);
const bank=c.window.BANKAI,q=id=>bank.find(u=>u.id===id),k3=bank.filter(u=>u.id.startsWith('3.'));
const ren=h=>String(h).replace(/<(svg|table)[\s\S]*?<\/\1>/g,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const MINIMAX='Spelträdet söks igenom med minimax.',ALFABETA='Spelträdet söks igenom med alfa–beta-beskärning (vänster gren först).';
const GAMLA=['Utgå från slutlägena.','Analysera spelarnas val med minimax.','Läs poängen i löven ur MAX:s perspektiv.',
 'Börja i den nedersta förgreningen','Följ alfa–beta från vänster till höger.','Håll reda på vilka slutlägen',
 'Undersök den vänstra grenen först.','Fortsätt genom trädet med alfa–beta-beskärning.','Gå igenom dragen från vänster till höger',
 'Använd gränserna från de drag som redan har prövats.'];
const MOTIVERA=['3.54b','3.56b','3.57a','3.57b','3.58b','3.66b','3.67b','3.68b','3.69b','3.70c','3.73b','3.73c','3.74b','3.74c','3.75b','3.75c','3.80b'];
const SÄRSKILDA=['3.44','3.45','3.79','3.80'];

test('en kort mening om sökmetoden i stället för instruktionsmeningarna',()=>{
 a.equal(k3.length,255);
 for(const u of k3){const txt=u.t+u.spelIntro+u.spelDelar.map(d=>d.fraga).join(' ');
  for(const g of GAMLA)a.ok(!txt.includes(g),u.id+' '+g);
  if(SÄRSKILDA.includes(u.id))continue;
  const n=[MINIMAX,ALFABETA].filter(x=>u.spelIntro.includes(x));a.equal(n.length,1,u.id);a.ok(u.t.includes(u.spelIntro),u.id);}
 // ai_bankredigering.INTROS (körs av nivåskriptet) får inte byta ut meningen mot de gamla varianterna igen.
 const py=fs.readFileSync(require('node:path').join(__dirname,'ai_bankredigering.py'),'utf8');
 a.doesNotMatch(py.slice(py.indexOf('INTROS = {'),py.indexOf('QUESTIONS = {')),/"Spelträdet söks igenom/);
});

test('öppna frågor på papper, flervalen kvar i Kunskapsgymmet',()=>{
 const medAlt=k3.filter(u=>u.t.includes('ul-alt')).map(u=>u.id);a.deepEqual([...medAlt],['3.14']);
 for(const u of k3){
  // Noderna heter A, B, C …, så ”Svar: B.” kan vara en nod. Bara flervalsdelar kontrolleras.
  for(const m of u.s.matchAll(/<span class="facit-mark">([a-e])\)<\/span>([\s\S]*?)(?=<span class="facit-mark">|$)/g)){
   const d=u.spelDelar.find(x=>x.etikett===m[1]),svar=(m[2].match(/Svar:<\/strong> ([^<]*)<\/p>/)||[])[1];
   if(u.id!=='3.14'&&(d.alternativ||[]).length&&!d.alternativ.some(x=>x.txt.length===1))a.doesNotMatch(svar,/^[A-D](?: och [A-D])?\.$/,u.id+m[1]+' svar med bokstav i huvudfacit');}
  if(u.id!=='3.14')a.doesNotMatch(u.s,/<ul><li><strong>[A-D]:<\/strong>/,u.id+' A–D-kommentarer i huvudfacit');
  for(const d of u.spelDelar)if((d.alternativ||[]).length)a.doesNotMatch(d.s,/Svar:<\/strong> [A-D](?: och [A-D])?\.<\/p>/,u.id+d.etikett+' delkortet svarar med bokstav');}
 // Flervalsdelarna har kvar sina alternativ i Kunskapsgymmet.
 for(const id of ['3.06','3.10','3.43','3.44','3.56','3.73','3.80'])a.ok(q(id).spelDelar.some(d=>(d.alternativ||[]).length>=2),id);
 a.ok(q('3.14').t.includes('Vilka av påståendena om alfa–beta stämmer?'));a.ok(!q('3.14').t.includes('Välj alla'));
 a.ok(q('3.10').s.includes('Svar:</strong> B kan som mest få värdet 4, och roten får redan 6 via A.</p>'));
});

test('ja/nej-frågor på papper ber om en motivering',()=>{
 for(const key of MOTIVERA){const id=key.slice(0,-1),et=key.at(-1),u=q(id);
  const m=u.t.match(new RegExp('<p>'+et+'\\) ([^<]*)</p>'));a.ok(m,key);a.ok(m[1].endsWith('? Motivera.'),key+' '+m[1]);
  a.ok(!u.spelDelar.find(d=>d.etikett===et).fraga.includes('Motivera'),key+' bara på papper');}
});

test('kortare text: snitt under 240 tecken på papper',()=>{
 const snitt=k3.reduce((s,u)=>s+ren(u.t).length,0)/k3.length;a.ok(snitt<240,String(snitt));
});
