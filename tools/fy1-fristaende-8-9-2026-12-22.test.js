'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const ctx = {window:{}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'..','uppgifter.js'),'utf8'),ctx);
const bank = new Map(ctx.window.BANK.map(t=>[t.id,t]));
const del = id=>bank.get(id.slice(0,-1)).spelDelar.find(d=>d.etikett===id.at(-1));

test('Dotterkärnan går att bestämma utan att namnet, masstalet eller symbolen står i frågan',()=>{
  for(const [id,atom,facit,namn] of [
    ['9.10a',88,'Radon-222',/radon|\bRn\b|222|²²²/],
    ['9.76b',84,'Bly-206',/bly|Pb|206|²⁰⁶/],
    ['9.110a',94,'Uran-234',/uran|234|²³⁴/],
    ['9.111a',94,'Uran-235',/uran|235|²³⁵/],
    ['9.119a',88,'Radon-222',/radon|\bRn\b|222|²²²/]
  ]){
    const t=bank.get(id.slice(0,-1)),d=del(id);
    assert.ok(d.t.startsWith(t.spelIntro),id);
    assert.match(d.t,new RegExp('atomnummer '+atom),id);
    assert.match(d.t,/alfa/,id);
    assert.doesNotMatch(d.t+d.ledtrad,new RegExp(namn,'i'),id);
    assert.ok(d.alternativ.find(a=>a.ratt).txt.startsWith(facit),id);
  }
  for(const [id,massa] of [['9.10b','222,017578'],['9.76a','205,974465'],['9.110b','234,040952'],['9.111b','235,043930']]){
    assert.ok(del(id).t.includes(massa),id);
  }
  const schema=bank.get('9.119').spelIntro;
  for(const s of ['4,785','4,602','5,5 %','Grundtillstånd','γ'])assert.ok(schema.includes(s),s);
  assert.match(del('9.119d').t,/5 300/);
});

test('Fristående begreppsfrågor har rätt sammanhang i fråga, ledtråd och facit',()=>{
  for(const [id,mönster] of [
    ['9.111c',/plutonium-239.*uran-235.*alfapartikel/i],
    ['9.49b',/polonium-210.*blykärna.*alfapartikel/i],
    ['9.26b',/järn-55.*mangan-55/i],
    ['KG-FY1-BP-04b',/Fluor-18.*syre-18/],
    ['8.8d',/Samma ström/],['8.164c',/inre resistans/]
  ]){
    const d=del(id);
    assert.equal(d.kgFristaende,true,id);
    assert.match(d.t,mönster,id);
    assert.ok(d.ledtrad && d.s,id);
  }
  assert.doesNotMatch(del('9.111c').s,/Pb|bly|polonium/i);
  assert.match(del('9.111c').s,/Urankärnan.*motsatta håll/);
  assert.doesNotMatch(del('9.1c').t,/nytt radon|tränga in|från marken/i);
  assert.match(del('9.1c').s,/från marken/);
  assert.match(del('8.5c').s,/Temperaturen i rummet stiger/);
  for(const id of ['8.60c','8.105d'])assert.equal(del(id).t.match(/\bkula\b/g).length,1);
});

test('Inledningen ligger en gång före varje del i kedjan och facit kräver inget tidigare kort',()=>{
  for(const id of ['8.43','8.54','8.94','8.163','9.15','9.56','9.65','9.111','9.119']){
    const t=bank.get(id);
    for(const d of t.spelDelar.filter(d=>!d.kgFristaende)){
      assert.equal(d.t,t.spelIntro+'<p>'+d.fraga+'</p>',id+d.etikett);
      assert.ok(!d.fraga.includes(t.spelIntro),id+d.etikett);
    }
  }
  assert.doesNotMatch(del('8.94c').fraga,/45 kr/);
  assert.doesNotMatch(del('8.54b').fraga,/180|120/);
  for(const t of bank.values())if([8,9].includes(t.kap)){
    for(const d of t.spelDelar||[]){
      assert.doesNotMatch(d.s||'',/detta kort|på kortet|(?:enligt|från) [a-g]\)/i,t.id+d.etikett);
    }
  }
});

test('Trådens diameter räknas med siffrorna i respektive version',()=>{
  const d=del('8.424b'),t=bank.get('8.424');
  const diameter=(V,L)=>2000*Math.sqrt(V/(L*Math.PI));
  const V=1e-3/8960;
  const blad=diameter(V,Math.sqrt(V/1.7e-8)), kort=diameter(1.116e-7,2.56);
  assert.match(d.t,/1,116·10⁻⁷ m³.*2,56 m/);
  assert.match(d.s,/1\{,\}116\\cdot10\^\{-7\}.*2\{,\}56/);
  for(const [svar,värde,html] of [[d.rättSvar,kort,d.s],[t.rättSvar[1],blad,t.s]]){
    assert.ok(Math.abs(svar-värde)<1e-10);
    assert.ok(html.includes('<strong>Svar:</strong> '+värde.toFixed(3).replace('.',',')+' mm.'));
  }
});
