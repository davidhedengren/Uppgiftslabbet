// Omgång 80: krafter, hastigheter och fält har komposanter. En fråga säger rakt ut vad eleven ska jämföra.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const BANKER=['uppgifter','uppgifter2','uppgifterma1','uppgiftermatf1','uppgiftermato1','uppgiftermato2'];
const FALT=new Set(['t','s','ledtrad','fraga','txt','kommentar','spelIntro']);
const falt=o=>!o||typeof o!=='object'?[]:Object.entries(o).flatMap(([k,v])=>typeof v==='string'?(FALT.has(k)?[v]:[]):falt(v));
const text=s=>s.replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ');
const alla=BANKER.flatMap(f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w)[0].map(q=>({f,q}))});
const val=({q})=>[[q,''],...(q.spelDelar||[]).map(d=>[d,d.etikett])].filter(([d])=>d.alternativ).map(([d,e])=>({id:q.id+e,alt:d.alternativ}));

test('komponent används bara om delar i en krets i fysiken',()=>{
  for(const {f,q} of alla)if(/^uppgifter2?$/.test(f)&&q.kap!==8)for(const s of falt(q))
    assert.doesNotMatch(text(s),/([kK]raft|[fF]ält|[fF]art|[tT]yngd|[vV]ågräta? |[lL]odräta? |[hH]orisontella? |[vV]ertikala? |vinkelräta |[xy]-)komponent/,f+' '+q.id);
});
test('frågan säger vad som ska jämföras, inte "hur förhåller sig"',()=>{
  for(const {f,q} of alla)assert.doesNotMatch([q.t,...(q.spelDelar||[]).flatMap(d=>[d.t||'',d.fraga||''])].map(text).join(' '),/[Hh]ur (de |graferna[^.?]*)?förhåller sig/,f+' '+q.id);
});
test('kommentaren till ett alternativ börjar inte med Ja eller Nej',()=>{
  for(const k of alla)for(const {id,alt} of val(k))for(const a of alt)assert.doesNotMatch(text(a.kommentar||'').trim(),/^(Ja|Nej)\. /,k.f+' '+id);
});
test('en rubrik har kolon, inte komma, före formeln',()=>{
  for(const {f,q} of alla)if(f==='uppgifter2')for(const m of (q.s||'').matchAll(/<p class="facit-rubrik">([^<]*)<\/p>/g))
    assert.doesNotMatch(m[1],/^[^:\\]*, \\\([^)]*=/,q.id);
});
test('alternativen till 8.564 och 8.573 har samma form',()=>{
  const hitta=id=>alla.find(x=>x.f==='uppgifter'&&x.q.id===id).q.alternativ;
  for(const id of ['8.564','8.573'])for(const a of hitta(id))assert.equal(text(a.txt).trim().split(/[.!?]\s/).length,1,id+' '+a.txt);
});
