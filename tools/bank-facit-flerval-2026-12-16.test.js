'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const rot=path.join(__dirname,'..');
const html=fs.readFileSync(path.join(rot,'index.html'),'utf8');
const ctx={APP_ROOT:'/'};
vm.runInNewContext(html.slice(html.indexOf('function plattaListor('),html.indexOf('\n}',html.indexOf('function LOS('))+2),ctx);
const {bankFacit,altFacit,LOS}=ctx;
const svar=text=>'<p class="facit-svar"><strong>Svar:</strong> '+text+'</p>';
const x={visaAlternativ:true,t:'<p>Välj ett alternativ.</p>',s:svar('En proton.'),
  alternativ:[{txt:'En elektron'},{txt:'En proton',ratt:true}]};

test('Samma svar i bankvyn visas en gång med alternativets aktuella bokstav',()=>{
  assert.equal(bankFacit(x),svar('B. En proton.'));
  assert.equal(bankFacit({...x,alternativ:[...x.alternativ].reverse()}),svar('A. En proton.'));
  assert.match(html,/box\.innerHTML=bankFacit\(uppgift\)/);
  assert.match(altFacit(x),/Rätt svar:<\/strong> B\. En proton/);
});

test('Öppna frågor, avvikande facit, flera rader och flera rätta behåller allt',()=>{
  for(const q of [
    {...x,visaAlternativ:false,t:'Vilken partikel?'},
    {...x,s:svar('En positivt laddad partikel.')},
    {...x,s:svar('En proton.')+svar('En elektron.')},
    {...x,s:svar('<em>En proton.</em>')},
    {...x,s:''},
    {...x,alternativ:x.alternativ.map(a=>({...a,ratt:true}))}
  ]) assert.equal(bankFacit(q),LOS(q.s)+altFacit(q));
});

test('Kontroll av flervalsfacit i alla sju matematik- och fysikbanker',t=>{
  for (const fil of ['uppgifter','uppgifter2','uppgifterma1','uppgifterma2','uppgiftermato1','uppgiftermato2','uppgiftermatf1']){
    const window={};
    vm.runInNewContext(fs.readFileSync(path.join(rot,fil+'.js'),'utf8'),{window});
    const bank=Object.values(window).find(Array.isArray);
    assert.ok(bank?.length,fil);
    const förenade=[];
    for(const q of bank.filter(q=>q.alternativ?.length)){
      const medBokstav=bankFacit(q);
      if(medBokstav===LOS(q.s)+altFacit(q)) continue;
      assert.equal(q.alternativ.filter(a=>a.ratt).length,1,q.id);
      const bokstav=String.fromCharCode(65+q.alternativ.findIndex(a=>a.ratt));
      const prefix='<strong>Svar:</strong> ';
      assert.ok(medBokstav.includes(prefix+bokstav+'. '), q.id);
      assert.equal(medBokstav.replace(prefix+bokstav+'. ',prefix).replace(/\s+/g,' '),LOS(q.s).replace(/\s+/g,' '),q.id);
      förenade.push(q.id);
    }
    t.diagnostic(fil+' med en gemensam svarsrad: '+förenade.length);
    if(fil==='uppgifter') for(const id of ['9.469','9.472','9.534']) assert.ok(förenade.includes(id));
  }
});
