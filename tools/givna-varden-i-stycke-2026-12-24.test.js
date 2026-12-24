// Omgång 204: ingen text ligger lös mellan två stycken i fysikens delfrågor.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(q=>!q.historisk)};
test('det givna värdet står i ett eget stycke',()=>{
  for(const f of ['uppgifter','uppgifter2']) for(const q of las(f)) for(const d of q.spelDelar||[]) assert.doesNotMatch((d.t||'').replace(/<svg[\s\S]*?<\/svg>/g,'<svg></svg>'),/<\/p>\s*(?!\\\[)[^<\s][^<]*<p\b/,q.id+d.etikett);
});
