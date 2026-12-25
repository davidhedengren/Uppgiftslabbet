'use strict';
/* Gemensam kontroll av facits svarsrad mot ett beräknat värde (2026-12-21).
   Användarbeslut 2026-11-24: antalet värdesiffror i facit är inte viktigt. Talet ska däremot vara det beräknade
   värdet, rätt avrundat till de siffror som visas, och i rätt enhet. Prefixet får skilja: 154 kN är samma svar som 154 000 N. */
const PREFIX={p:1e-12,n:1e-9,'µ':1e-6,'μ':1e-6,m:1e-3,c:1e-2,d:1e-1,k:1e3,M:1e6,G:1e9};
const UPPH={'⁰':0,'¹':1,'²':2,'³':3,'⁴':4,'⁵':5,'⁶':6,'⁷':7,'⁸':8,'⁹':9,'⁻':'-'};
const ANDRA={'liter m³':1e-3,'minuter s':60,'minuter h':1/60};
function platt(s){
 return String(s).replace(/<[^>]*>/g,' ').replace(/&nbsp;|\u00a0/g,' ').replace(/\{,\}/g,',').replace(/\\cdot/g,' · ').replace(/10\^\{?(-?\d+)\}?/g,(_,e)=>'10e'+e)
  .replace(/10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)/g,(_,e)=>'10e'+[...e].map(x=>UPPH[x]).join(''))
  .replace(/\\(?:mathrm|text|,|;|!|\(|\)|\[|\]| )/g,' ').replace(/\\approx/g,'≈').replace(/\^\{?2\}?(?!\d)/g,'²').replace(/\^\{?3\}?(?!\d)/g,'³').replace(/\^?\\circ/g,'°').replace(/\\%/g,'%').replace(/[{}]/g,'').replace(/−/g,'-').replace(/\s+/g,' ').trim();
}
const svarsrader=s=>[...String(s).matchAll(/<p class="facit-svar"><strong>Svar:<\/strong> ([\s\S]*?)<\/p>/g)].map(m=>platt(m[1]));
/* Första talet i svarsraden: värdet, storleken på den sista siffran som visas och enheten. */
function forsta(rad){
 const m=rad.match(/(-?)(\d{1,3}(?: \d{3})+(?!\d)|\d+)(?:,(\d+))? ?(?:· ?10e(-?\d+))? ?([^\s,.;]*)/);if(!m)return null;
 const hel=m[2].replace(/ /g,''),dec=m[3]||'',e=10**Number(m[4]||0);
 const steg=dec?10**-dec.length:10**(hel==='0'?0:hel.match(/0*$/)[0].length);
 return {v:(m[1]?-1:1)*Number(hel+'.'+(dec||'0'))*e,steg:steg*e,enhet:m[5]};
}
function faktor(fran,till){
 fran=String(fran||'');till=platt(till||'').replace(/[ .]/g,'');
 if(!till||!fran||fran===till)return 1;
 if(ANDRA[fran+' '+till])return ANDRA[fran+' '+till];
 const dela=x=>{const p=x.match(/^([pnµμmcdkMG])([a-zA-ZΩ].*)$/);return p?[p[2],PREFIX[p[1]],/^m[²³]/.test(p[2])?Number({'²':2,'³':3}[p[2][1]]):1]:[x,1,1];};
 const [a,fa,na]=dela(fran),[b,fb,nb]=dela(till);
 if(a!==b)return till.length&&a===till?fa**na:b===fran?1/fb**nb:1;
 return fa**na/fb**nb;
}
/* null om svarsraden stämmer, annars en förklaring. enhet är svarsfältets enhet. */
function avvikelse(rad,varde,enhet){
 const f=forsta(rad);if(!f)return 'inget tal: '+rad;
 const k=faktor(f.enhet,enhet),v=f.v*k,fel=Math.abs(v-varde);
 if(fel>f.steg*k*0.5*(1+1e-6)+1e-12*Math.abs(varde))return `${rad} mot ${varde} ${platt(enhet||'')}`;
 if(varde&&fel>0.05*Math.abs(varde))return `${rad} är för grovt avrundat, värdet är ${varde} ${platt(enhet||'')}`;
 return null;
}
module.exports={platt,svarsrader,forsta,faktor,avvikelse};
