const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgifter.js'),'utf8'))(w);const Q=(w.BANK.uppgifter||w.BANK).filter(q=>!q.historisk),q=id=>Q.find(q=>q.id===id);
const ren=s=>String(s||'').replace(/<svg[\s\S]*?<\/svg>/g,'').replace(/\{,\}/g,',').replace(/\\(?:mathrm|text)\s*\{([^{}]*)\}/g,'$1').replace(/\\[,; ]|\u00a0/g,' ');
const F={hk:/1 hk ?(?:=|\\approx) ?([\d,]+)/,kcal:/1 kcal ?(?:=|\\approx) ?([\d ,]+)/,atm:/1 atm ?(?:=|\\approx) ?([\d ,]+)/,mmHg:/1 mmHg ?(?:=|\\approx) ?([\d ,]+)/};
// Omgång 48 (2026-12-22): ovanliga omräkningsfaktorer är givna och lika i hela Fy1.
test('hk, kcal, atm och mmHg är givna där facit räknar om med dem, med samma värde överallt',()=>{
  const V={hk:'735,5',kcal:'4186',atm:'101300',mmHg:'133,3'},fel=[];
  for(const u of Q)for(const o of [u,...(u.spelDelar||[])])for(const e in F){const m=ren(o.s).match(F[e]);if(!m)continue;
    if(m[1].replace(/ /g,'')!==V[e])fel.push(u.id+' '+m[0]);
    if(!ren((o.kgInstruktion||'')+' '+o.t).includes('1 '+e+' ='))fel.push(u.id+(o.etikett||'')+' '+e+' är inte given')}
  assert.deepEqual(fel,[]);
});
test('Svaren följer de givna värdena och de andra tabellvärdena godtas',()=>{
  const n=(a,b)=>assert.ok(Math.abs(a-b)<=1e-9*Math.abs(b),a+' '+b);
  n(q('2.29').rättSvar[0],2000*4186);n(q('2.29').rättSvar[1],2000*4186/3.6e6);n(q('2.33').rättSvar[5],500*4186);n(q('2.32').rättSvar[3],1.5*735.5);
  n(q('2.29').svarTabell[0][0],2000*4184);n(q('2.33').svarTabell[5][0],500*4184);n(q('2.32').svarTabell[3][0],1.5*735);n(q('6.210').rättSvar,506500*6.02e-3/(8.31*273));
});
