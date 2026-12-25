// Omgång 324: facitrubrikerna säger vad steget visar, och facit slutar inte med en checklista.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(q=>!q.historisk);};
const banker=Object.fromEntries(['uppgifter','uppgifter2','uppgifterma1','uppgiftermatf1','uppgiftermato1','uppgiftermato2'].map(f=>[f,las(f+'.js')]));
const facit=q=>[q.s||'',...(q.spelDelar||[]).map(d=>d.s||'')];
test('ingen rubrik säger bara att något ska tolkas eller bedömas',()=>{
  const TOM=/^(Tolka|Tolka (svaret|resultatet|tecknet|tecknen|faktorn|kvoten|värdet|derivatan|konstanten|i figuren|i situationen|och kontrollera)|Tolka: .*|Bedöm påståendet|Avgränsa slutsatsen|Motivera fullständigheten|Kontrollera ditt resonemang)$/;
  const fel=[];
  for(const [f,b] of Object.entries(banker)) for(const q of b) for(const s of facit(q))
    for(const m of s.matchAll(/<p class="facit-rubrik">([\s\S]*?)<\/p>/g)) if(TOM.test(m[1].trim())) fel.push(f+' '+q.id+': '+m[1]);
  assert.deepEqual(fel,[]);
});
test('facit har ingen checklista, och K-raden står kvar i Ma1',()=>{
  const fel=[];
  for(const [f,b] of Object.entries(banker)) for(const q of b)
    if(facit(q).some(s=>/Kontrollera ditt resonemang/.test(s))) fel.push(f+' '+q.id);
  assert.deepEqual(fel,[]);
  // agent/PEDAGOGISKA_REGLER.md: facit säger vad som krävs för K-poängen.
  for(const id of ['0.591','0.592','1.141','1.201']) assert.match(banker.uppgifterma1.find(q=>q.id===id).s,/Kommunikation \(1 A-poäng\)/,id);
});
test('korten som fick text borttagen har kvar sin svarsrad sist',()=>{
  for(const id of ['0.558','0.566','0.588','0.591','0.592','1.141','1.201','1.246']){
    const s=banker.uppgifterma1.find(q=>q.id===id).s;
    assert.match(s,/<p class="facit-svar"><strong>Svar:<\/strong>(?:(?!<\/p>)[\s\S])*<\/p>\s*<\/div>\s*(?:<p><strong>Kommunikation \(1 A-poäng\)[\s\S]*<\/p>)?\s*$/,id);
    assert.equal((s.match(/<li\b/g)||[]).length,(s.match(/<\/li>/g)||[]).length,id);
  }
});
