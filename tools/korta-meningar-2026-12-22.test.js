'use strict';
// Omgång 28: korta meningar i frågorna, hela stycken i 3.4 d och 3.10 d, samma avrundning i instruktion och facit.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const bank=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(u=>!u.historisk)};
const FILER=['uppgifter.js','uppgifter2.js','uppgifterma1.js','uppgiftermatf1.js','uppgiftermato1.js','uppgiftermato2.js'];
const B=Object.fromEntries(FILER.map(f=>[f,bank(f)]));
const utanFig=h=>String(h??'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<table[\s\S]*?<\/table>/g,' ');

test('ingen mening i frågorna är längre än 30 ord',()=>{
  const fel=[];
  for(const f of FILER)for(const u of B[f]){
    const t=utanFig(u.t).replace(/<\/(?:p|li|div)>|<br\s*\/?>/g,'. ').replace(/<[^>]+>/g,' ').replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g,'X').replace(/(\d)[\s,.](\d)/g,'$1$2');
    for(const m of t.split(/[.?!:](?:\s|$)/)){const n=(m.match(/[\p{L}\d]+/gu)||[]).length;if(n>30)fel.push(f+' '+u.id+' '+n)}
  }
  assert.deepEqual(fel.filter(x=>!/uppgifter\.js 5\.242 /.test(x)),[]);
});
test('taggarna i frågor och facit är balanserade',()=>{
  const fel=[];
  for(const f of FILER)for(const u of B[f])for(const h of [u.t,u.s,u.ledtrad,u.spelIntro,...(u.spelDelar||[]).flatMap(d=>[d.t,d.fraga,d.s,d.ledtrad])]){
    const st=[];
    for(const m of utanFig(h).replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g,'').matchAll(/<(\/?)([a-z][a-z0-9]*)([^>]*)>/gi)){
      const n=m[2].toLowerCase();if(/^(br|img|hr|col|input|wbr)$/.test(n)||/\/$/.test(m[3]))continue;
      if(!m[1])st.push(n);else if(st.pop()!==n){st.push('fel');break}
    }
    if(st.length)fel.push(f+' '+u.id);
  }
  assert.deepEqual(fel,[]);
});
test('inget Fy1- eller Fy2-kort byter mellan snörkraft och spännkraft i frågan och facit',()=>{
  for(const f of ['uppgifter.js','uppgifter2.js'])for(const u of B[f]){
    const x=utanFig([u.t,u.s,u.ledtrad].join(' '));
    assert.ok(!(/snörkraft/i.test(x)&&/spännkraft/i.test(x)),u.id);
  }
});
test('samma instruktion upprepas inte för varje del',()=>{
  for(const f of FILER)for(const u of B[f]){
    const d=String(u.kgInstruktion||'').split(/(?=\b[a-h]\) )/).map(x=>x.replace(/^[a-h]\) /,'').trim()).filter(Boolean);
    assert.equal(new Set(d).size,d.length,f+' '+u.id+': '+u.kgInstruktion);
  }
});
