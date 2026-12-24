// Omgång 212: om räkningen slutar i 6,0 Ns står det 6,0 Ns i svaret också, inte 6 Ns. Kalkylbladen med belopp säger kronor.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const ren=s=>(s||'').replace(/<svg[\s\S]*?<\/svg>|<img[^>]*>|<[^>]+>|\\[()]/g,' ').replace(/\{,\}/g,',').replace(/\u00a0|\u202f/g,' ').replace(/\s+/g,' ').trim();
const UNDANTAG=new Set(['4.93','3.354','4.18','6.302','8.446']); // antal, tiopotenser och jämförelser
test('svaret har kvar nollan när det annars bara blir en siffra',()=>{
  for(const f of ['uppgifter','uppgifter2'])for(const q of las(f)){
    if(UNDANTAG.has(q.id))continue;
    for(const s of [q.s,...(q.spelDelar||[]).map(d=>d.s)]){let pos=0;
      for(const m of (s||'').matchAll(/<p class="facit-svar">[\s\S]*?<\/p>/g)){
        const matte=[...s.slice(pos,m.index).matchAll(/\\\[([\s\S]*?)\\\]/g)].map(x=>ren(x[1]));pos=m.index+m[0].length;
        const tal=[...(matte.at(-1)||'').matchAll(/(?:\\approx|=) ?-?(\d+,\d*0)(?!\d)/g)].at(-1)?.[1];
        const kort=tal?.replace(/,?0+$/,'');if(!tal||!/^(0,)?[1-9]$/.test(kort))continue;
        const svar=ren(m[0]);
        assert.ok(!new RegExp('(?<![\\d,])'+kort+'(?![\\d,])').test(svar)||svar.includes(tal),q.id+': '+tal+' | '+svar)}}}});
test('kalkylbladen säger att beloppen är i kronor',()=>{const b=las('uppgifterma1');for(const id of ['6.43','6.45','6.47'])for(const s of [b.find(q=>q.id===id).t,...b.find(q=>q.id===id).spelDelar.map(d=>d.t)])assert.match(s,/i kronor/,id)});
