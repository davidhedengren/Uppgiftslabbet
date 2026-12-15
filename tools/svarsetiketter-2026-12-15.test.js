'use strict';
// Felrapport Ma1 2.337 (2026-12-15): ”vad är a) b) och c) ?”. En uppgift med flera svar utan a), b) i texten
// måste ha svarEtiketter eller svarsstruktur ”mängd”, annars visar Kunskapsgymmet rutorna som deluppgifter a, b, c.
// Skript: tools/svarsetiketter-2026-12-15.py
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const BANKER = ['uppgifterma1.js','uppgifterma2.js','uppgiftermato1.js','uppgiftermato2.js','uppgiftermatf1.js','uppgifter.js','uppgifter2.js'];
const las = f => {const c={window:{}};vm.runInNewContext(fs.readFileSync(path.join(__dirname,'..',f),'utf8'),c);
  return JSON.parse(JSON.stringify(Object.values(c.window).find(Array.isArray)));};
const synlig = h => String(h||'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ');
const MANGD = ['mängd','mangd','lösningsmängd','losningsmangd'];

test('Ingen uppgift med flera svar visas som deluppgifter a, b, c när texten saknar deluppgifter',()=>{
  const fel=[];
  for(const f of BANKER)for(const t of las(f)){
    if(t.historisk||t.spel===false||!Array.isArray(t.rättSvar)||t.rättSvar.length<2)continue;
    if(Array.isArray(t.svarEtiketter)&&t.svarEtiketter.length)continue;
    if(t.spelDelning==='deluppgifter'&&(t.spelDelar||[]).length>1)continue;
    const st=String(t.svarsstruktur||'').toLowerCase();
    if(MANGD.includes(st))continue;
    const delar=['ordnad','deluppgifter','delar','flera_delar'].includes(st)
      ||['flera_delar','flera delar','deluppgifter'].includes(String(t.svarstyp||'').toLowerCase())
      ||t.rättSvar.some(Array.isArray);
    if(!delar)continue;
    if(/(^|\s)[a-d]\)/.test(synlig(t.t)))continue;
    fel.push(f+' '+t.id);
  }
  assert.deepEqual(fel,[]);
});

test('2.337 har namngivna svarsrutor och samma svar som förut',()=>{
  const t=las('uppgifterma1.js').find(x=>x.id==='2.337');
  assert.deepEqual(t.svarEtiketter,['y när x = 0','y när x = 1','y när x = 2']);
  assert.deepEqual(t.rättSvar,[0,1,2].map(x=>-x+5));
});

test('Etiketterna har lika många namn som svar, och lösningsmängderna är märkta',()=>{
  for(const f of ['uppgifterma1.js','uppgifterma2.js','uppgiftermato1.js'])for(const t of las(f)){
    if(Array.isArray(t.svarEtiketter)&&Array.isArray(t.rättSvar)&&!(t.spelDelar||[]).length)
      assert.equal(t.svarEtiketter.length,t.rättSvar.length,f+' '+t.id);
  }
  const mato1=las('uppgiftermato1.js');
  for(const id of ['2.29','2.282','4.159','4.162','4.190','4.202','4.238','4.239','4.241','1.491','1.530'])
    assert.equal(mato1.find(x=>x.id===id).svarsstruktur,'mängd',id);
});
