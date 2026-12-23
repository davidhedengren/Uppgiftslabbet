const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=(f,b)=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return (w[b].uppgifter||w[b]).filter(q=>!q.historisk)};
const M3=las('uppgiftermato1','BANKMATO1'),MF=las('uppgiftermatf1','BANKMATF1'),M1=las('uppgifterma1','BANKMA1');
const bar=s=>String(s||'').replace(/<svg[\s\S]*?<\/svg>|<table[\s\S]*?<\/table>|<code[\s\S]*?<\/code>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g,' ¤ ').replace(/<[^>]+>/g,' | ').replace(/\s+/g,' ');
const texter=q=>[q.t,q.s,q.ledtrad,...(q.alternativ||[]).flatMap(a=>[a.txt,a.kommentar]),...(q.spelDelar||[]).flatMap(d=>[d.t,d.fraga,d.s,d.ledtrad])].map(bar);
// Omgång 49 (2026-12-23): integrationskonstanten C, funktionerna F och G och andra variabler med versal är matematik i texten.
test('Konstanten C och funktionen F är matematik i Ma3c och Matf1',()=>{
  const fel=[];
  for(const b of [M3,MF])for(const q of b)for(const s of texter(q)){const m=s.match(/(?:[Kk]onstanten|bestämmer|[Dd]erivera|oavsett|alla) [CFGK](?=[ ,.?|]|$)|(?:^|[|] ?)F (?:är|har|ökar|växer)\b/);if(m)fel.push(q.id+' '+m[0])}
  assert.deepEqual([...new Set(fel)],[]);
});
test('Formler som stod som vanlig text är matematik',()=>{
  const q=(b,id)=>b.find(q=>q.id===id);
  assert.match(q(M1,'0.568').t,/\\\(V=\\dfrac\{pt\}\{1\\,000\}\\\)/);assert.match(q(M1,'1.168').t,/\\\(U=IR\\\)/);assert.match(q(M1,'7.28').s,/38\{,\}2\\text\{ m\}\\le P\\lt38\{,\}6/);
  assert.equal(q(M1,'7.28').alternativ.filter(a=>a.ratt&&/\\le P\\lt38\{,\}6/.test(a.txt)).length,1);assert.match(q(MF,'4.674').s,/\\\(M-0\{,\}25Mh=0\\\)/);
});
