// Omgång 327: punkter, mängder och händelser skrivs som matematik i hela kortet, inte bara ibland.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(q=>!q.historisk);};
const ren=h=>String(h||'').replace(/<(svg|table|code)[\s\S]*?<\/\1>/g,' ').replace(/<[^>]+>/g,' ').replace(/&nbsp;|\s+/g,' ');
// Celsius, Fahrenheit, grenen ”ej A”, I-termer och funktionen T är inte punkter eller mängder.
const UNDANTAG={uppgifterma1:['1.1020','1.1546','1.1551','5.647'],uppgiftermatf1:['3.319','4.116','4.503'],uppgiftermato1:['2.1286'],uppgiftermato2:['3.540']};
for(const f of Object.keys(UNDANTAG)) test(f+': samma bokstav står inte både som text och som matematik',()=>{
  const fel=[];
  for(const q of las(f)){
    if(UNDANTAG[f].includes(q.id)) continue;
    const x=ren([q.t,q.s,q.ledtrad,...(q.alternativ||[]).flatMap(a=>[a.txt,a.kommentar])].join(' § '));
    const mat=new Set([...x.matchAll(/\\\(([A-Z])\\\)/g)].map(m=>m[1]));
    const text=x.replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g,' ¤ ');
    const m=[...text.matchAll(/(?<![\p{L}\d.\-–"”])([A-Z])(?![\p{L}\d)])/gu)].find(m=>mat.has(m[1]));
    if(m) fel.push(`${q.id}: ${text.slice(Math.max(0,m.index-20),m.index+15)}`);
  }
  assert.deepEqual(fel,[]);
});
test('rätt svar på flervalskorten är fortfarande ett av alternativen',()=>{
  const b=las('uppgiftermato1');
  for(const id of ['3.1385','3.1410','3.1439','1.1533','2.1804']){
    const q=b.find(q=>q.id===id),ratt=q.alternativ.filter(a=>a.ratt).map(a=>a.txt);
    if(typeof q.rättSvar==='string'&&q.rättSvar.length>1) assert.ok(ratt.includes(q.rättSvar),id);
  }
});
