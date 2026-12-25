// Omgång 326: rubriken namnger deriveringsregeln, och talet e nämns inte i gränsvärdesområdet.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(q=>!q.historisk);};
test('ingen rubrik är bara "Derivera", "Ta ln" eller "Logaritmera"',()=>{
  const fel=[];
  for(const f of ['uppgiftermatf1','uppgiftermato1','uppgiftermato2']) for(const q of las(f))
    for(const s of [q.s||'',...(q.spelDelar||[]).map(d=>d.s||'')])
      if(/facit-rubrik">(Derivera|Derivera funktionen|Ta ln|Logaritmera)<\/p>/.test(s)) fel.push(f+' '+q.id);
  assert.deepEqual(fel,[]);
});
test('gränsvärdeskorten på nivå 1 och 2 i Ma3c nämner inte talet e',()=>{
  const fel=las('uppgiftermato1').filter(q=>q.omr==='gransvarde'&&q.traningsniva<=2&&/\be\^|\\\(e\\\)|[Tt]alet e\b/.test([q.t,q.s,q.ledtrad].join(' '))).map(q=>q.id);
  assert.deepEqual(fel,[]);
});
