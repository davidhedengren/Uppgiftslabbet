'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'..','uppgifter.js'),'utf8');
const bank=JSON.parse(src.slice(src.indexOf('['),src.lastIndexOf(']')+1));
const newton=bank.filter(t=>/^newton[123]$/.test(t.omr));
const q=n=>bank.find(x=>x.id==='4.'+n);
const text=s=>s.replace(/<svg\b[\s\S]*?<\/svg>/g,'').replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim();
const svg=s=>s.match(/<svg\b[\s\S]*?<\/svg>/g)||[];
function forces(s){
  return Array.from(s.matchAll(/<g data-force-origin="([^"]+)" data-force-vector="([^"]+)"><line x1="([^"]+)" y1="([^"]+)"/g),m=>{
    const p=m[1].split(',').map(Number);
    assert.deepEqual(p,[+m[3],+m[4]],'Både pilen och metadata ska börja i angreppspunkten');
    return [...p,...m[2].split(',').map(Number)];
  });
}
test('Newtons lagar har en gemensam inledning och samma antal frågor och facitdelar',()=>{
  assert.ok(newton.length>=397);
  for(const t of newton){
    const count=(t.t.match(/<li>/g)||[]).length;
    assert.equal(count,(t.s.match(/class="facit-del"/g)||[]).length,t.id);
    assert.doesNotMatch(t.t,/<p>Rita av [^<]+<\/p>\s*<ol type="a"><li>Vilka/,t.id);
    if(!t.spelDelar)continue;
    assert.equal(count,t.spelDelar.length,t.id);
    assert.ok(t.t.startsWith(t.spelIntro),t.id);
    const intro=text(t.spelIntro);
    for(const d of t.spelDelar){
      const id=t.id+d.etikett;
      const full=text(d.t);
      assert.ok(full.startsWith(intro)&&full.endsWith(text(d.fraga)),id);
      const rest=full.slice(intro.length).trim();
      assert.ok(rest&&!rest.includes(intro),id);
      for(const sentence of intro.split(/(?<=[.!?])\s+/)){
        if(sentence.length>32)assert.ok(!rest.includes(sentence),id+' upprepar '+sentence);
      }
    }
  }
});
test('4.237 och 4.721 har korta frågor och oförändrade fysikaliska svar',()=>{
  const t=q(237);
  assert.match(q(721).t,/Vid starten ger en raketmotor /);
  assert.ok(Math.abs(q(721).rättSvar-7150000/(9.82+3.2))<1e-6);
  assert.equal(q(721).svarEnhet,'kg');
  assert.equal(t.spelDelar[0].fraga,'Hur stor är tyngdkraften på stången?');
  for(const d of t.spelDelar){
    assert.equal((text(d.t).match(/skivstång/gi)||[]).length,1);
    assert.doesNotMatch(d.fraga,/80 kg|0,60|skivstång/i);
    assert.equal(svg(d.t).length,d.etikett==='d'?0:1);
  }
  for(const s of [t.t,t.spelIntro,...t.spelDelar.map(d=>d.t)]){
    for(const fig of svg(s)){
      assert.doesNotMatch(fig,/F₁\s*\+|sammanlagda lyftkraften|80 kg/);
      assert.deepEqual(forces(fig).map(f=>f.slice(0,2)),[[205,177],[295,177],[250,172]]);
    }
  }
  assert.deepEqual(t.svarEnhet,['N','N','N','N']);
  [80*9.82,80*.6,80*(9.82+.6),80*9.82].forEach((v,i)=>assert.ok(Math.abs(v-t.rättSvar[i])<1e-6));
});
test('Ändrade kraftlägen, enheter och delkort med eget mellanresultat',()=>{
  assert.doesNotMatch(q(34).s,/kg\/\(m\/s²\)/);
  assert.match(q(34).s,/2,0 kg/);
  assert.match(q(569).t,/Säcken lyfts bort/);
  for(const d of q(569).spelDelar.slice(1)){
    assert.match(d.t,/utan last/);
    assert.doesNotMatch(d.t,/50 kg/);
  }
  for(const n of [4,53,85,173,201,237,240,298,558,655,678,681,685,686,714,715,720,724]){
    for(const d of q(n).spelDelar)assert.doesNotMatch(d.fraga,/^(En |Ett |Diagrammet visar |Pelle har )/,n+d.etikett);
  }
  assert.match(q(201).spelDelar[1].t,/1,5 m\/s²/);
  assert.match(q(724).spelDelar[3].t,/5,975 m\/s/);
  for(const n of [93,298])assert.equal(svg(q(n).spelDelar.at(-1).t).length,0);
});
test('Ballongens tyngdpunkt, knut och lyftkraft samt skärmen och selen',()=>{
  for(const n of [1089,1397]){
    const s=q(n).t, m=s.match(/<ellipse cx="(\d+)" cy="(\d+)"/);
    const [lift,weight,rope]=forces(s).sort((a,b)=>a[1]-b[1]||a[3]-b[3]);
    assert.deepEqual(weight.slice(0,2),[+m[1],+m[2]]);
    assert.deepEqual(lift.slice(0,2),weight.slice(0,2));
    assert.ok(lift[3]<0&&weight[3]>0);
    if(n===1397){assert.equal(rope[1],195);assert.equal(lift[3]+weight[3]+rope[3],0)}
  }
  for(const [n,s] of [[1420,q(1420).t],[136,q(136).s],[413,q(413).s],[422,q(422).s]]){
    const [up,down]=forces(s);
    assert.equal(up[0],down[0]);
    assert.equal(up[1],n===422?189:104);
    assert.ok(down[1]>=194&&down[1]<=196&&down[3]>0);
    assert.ok([1420,136].includes(n)?-up[3]===down[3]:-up[3]>down[3]);
  }
  for(const n of [166,1424])assert.match(q(n).t,/Curlingsten med handtag/);
  assert.deepEqual(forces(q(1424).t),[[200,135,-144,0]]);
});
test('Tyngdkraft i klossens mitt, normalkraft och friktion på undersidan',()=>{
  const ids=[980,981,983,984,985,986,987,988,989,990,991,992,993,998,999,1001];
  for(const n of ids){
    assert.ok(svg(q(n).s).length);
    for(const t of [q(n),...q(n).spelDelar])for(const s of svg(t.s)){
      const f=forces(s);
      for(const r of s.matchAll(/<rect x="(\d+)" y="109" width="64" height="42"/g)){
        const x=+r[1]+32;
        assert.ok(f.some(([a,b,u,v])=>a===x&&b===130&&!u&&v>0),n);
        if(s.includes('>N</tspan>'))assert.ok(f.some(([a,b,u,v])=>Math.abs(a-x)<4&&b===151&&!u&&v<0),n);
      }
      if([983,989,990].includes(n)&&s.includes('>f</tspan>')) assert.ok(f.some(([,y,u])=>y===151&&u<0),n);
    }
  }
});
