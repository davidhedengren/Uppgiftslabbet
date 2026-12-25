// Omgång 338: hörn, vinklar och trianglar skrivs som formel i hela kortet, och ledtrådar använder inga okända beteckningar.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(q=>!q.historisk);};
const prosa=v=>v.replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)/g,'¤').replace(/<[^>]+>/g,' ');
const OMR=/^(sinussatsen|sinussatsen_tva_fall|cosinussatsen|areasatsen|trig_tillampningar|koordinatgeometri)$/;
const FOREMAL=new Set(['4.116','4.656']); // bil A och mast A är namn på föremål
for(const [namn,f] of [['ma1','uppgifterma1'],['ma3c','uppgiftermato1']])test(namn+': vinklar och trianglar som formel',()=>{
  const fel=[];
  for(const q of las(f)){if(!OMR.test(q.omr)||namn==='ma3c'&&FOREMAL.has(q.id))continue;
    const falt=[q.t,q.s,q.ledtrad,q.spelIntro,...(q.spelDelar||[]).flatMap(d=>[d.t,d.s,d.fraga,d.ledtrad]),...(q.alternativ||[]).flatMap(a=>[a.txt,a.kommentar])].filter(Boolean);
    if(!/\\\((?:\\angle ?)?[A-D]{1,4}\\\)/.test(falt.join(' ')))continue;
    for(const v of falt){const m=prosa(v).match(/(?<![\p{L}\d⁻–-])[A-D]{1,4}(?![\p{L}–])/u);if(m)fel.push(q.id+' '+m[0]);}}
  assert.deepEqual([...new Set(fel)],[]);
});
test('Ledtrådar i Fy1 4.219, 7.250 och Fy2 6.38 nämner bara det som finns i frågan',()=>{
  const A=new Map(las('uppgifter').map(q=>[q.id,q])),B=new Map(las('uppgifter2').map(q=>[q.id,q]));
  for(const q of [A.get('4.219'),A.get('7.250'),B.get('6.38')])assert.doesNotMatch(q.ledtrad.replace(/°C/g,''),/(?<!\p{L})[A-Z](?!\p{L})/u,q.id);
});
