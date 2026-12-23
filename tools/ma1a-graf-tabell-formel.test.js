'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const context = {window:{}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../uppgifterma1.js'),'utf8'),context);
const bank = JSON.parse(JSON.stringify(context.window.BANKMA1));
const task = n => bank.find(t=>t.id==='2.'+n);
const tasks = Array.from({length:105},(_,i)=>task(660+i));
const answer = n => task(n).rättSvar;
const rows = html => Array.from(html.matchAll(/<tr>(.*?)<\/tr>/g),
  row=>Array.from(row[1].matchAll(/<td>(.*?)<\/td>/g),cell=>cell[1]==='?'?'?':Number(cell[1].replace('−','-').replace(',','.'))));

// Uppgifter där eleven bestämmer linjens formel flyttades 2026-12-15 till rätt område
// (tools/ma1-representationer-urval-2026-12-15.py).
const BLF='bestamma_linjar_funktion', LF='linjara_funktioner';
const FLYTTADE = Object.fromEntries([
  ...['665','673','678','684','687','737','742','748','756','757','760','762','753','708','744','743','751','758',
      '755','763','761','746'].map(n=>[n,BLF]),
  ...['733','754','764','759'].map(n=>[n,LF]),
]);

test('Ma1a har egna versioner med hela facit och samma verktyg inom varje uppgift',()=>{
  let svg=0;
  for(const t of tasks){
    assert.deepEqual(t.kurs,['1a'],t.id);
    assert.equal(t.omr,FLYTTADE[t.id.slice(2)]||'representationer',t.id);
    assert.doesNotMatch(JSON.stringify(t),/funktionsuttryck/i);
    assert.ok(t.ledtrad && t.s.includes('facit-svar') && t.s.includes('facit-steglista'));
    assert.equal(t.spel,t.självrättning);
    assert.ok(!t.geogebra || t.miniräknare);
    for(const d of t.spelDelar||[]){
      assert.ok(d.t.startsWith(t.spelIntro));
      assert.ok(d.ledtrad && d.s.includes('facit-svar'));
      assert.equal(d.miniräknare,t.miniräknare);
      assert.equal(d.geogebra,t.geogebra);
    }
    for(const [bild] of (t.t+t.s).matchAll(/<svg[\s\S]*?<\/svg>/g)){
      assert.match(bild,/aria-label="[^"]+"/);
      assert.match(bild,/viewBox=/);
      svg++;
    }
    if(t.traningsniva>=4)assert.ok(t.spel);
  }
  assert.equal(svg,42);
  assert.deepEqual([4,5].map(l=>tasks.filter(t=>t.traningsniva===l).length),[6,6]);
});

test('Värdetabeller med luckor har rätt ordning, talpar och facit även när x saknas',()=>{
  const slopes = {
    660:[35,240],664:[-75,1200],666:[2,-1],667:[-2,8],672:[3,2],675:[45,80],
    681:[-15,200],683:[-1,5],686:[5,-2],689:[70,40],694:[7,5],695:[2.5,0],
    696:[-3,60],698:[-.5,2],710:[5,10],712:[48,0],715:[35,20],716:[.5,-1],
    725:[1,-3],728:[1,-6],732:[2,-3],738:[-1.5,12],740:[-1,-1],748:[-2,12],760:[2.5,1]
  };
  for(const [id,[a,b]] of Object.entries(slopes)){
    const t=task(id), [xs,ys]=rows(t.t), values=[].concat(t.rättSvar);
    let pos=0;
    for(let i=0;i<xs.length;i++){
      if(xs[i]==='?')xs[i]=values[pos++];
      if(ys[i]==='?')ys[i]=values[pos++];
      assert.equal(ys[i],a*xs[i]+b,t.id);
    }
    assert.equal(pos,values.length);
    if(rows(t.s).length)assert.deepEqual(rows(t.s),[xs,ys]);
  }
  assert.equal(answer(760)[1]-answer(760)[0],13);
});

test('Varje flervalsfråga har exakt en formel som stämmer med båda kontrollpunkterna',()=>{
  const points={
    662:[[0,3],[1,5]],669:[[0,90],[6,54]],674:[[0,6],[1,10]],679:[[0,7],[4,5]],
    682:[[0,1],[2,5]],685:[[0,2],[2,6]],691:[[0,15],[1,19]],692:[[0,90],[2,82]],
    693:[[0,4],[3,4]],703:[[0,2],[2,8]],709:[[1,140],[6,40]],717:[[1,4],[3,10]],
    718:[[0,-3],[2,1]],726:[[0,3],[3,0]],731:[[-4,0],[6,5]],739:[[0,-2],[-3,1]]
  };
  for(const t of tasks.filter(t=>t.alternativ)){
    assert.equal(t.visaAlternativ,true);
    assert.equal(t.alternativ.length,4);
    assert.equal(t.alternativ.filter(o=>o.ratt).length,1);
    for(const o of t.alternativ){
      const f=o.txt.slice(4,-2).replace('{,}','.');
      const [k,m]=f.split('x');
      const a=m==null?0:k===''?1:k==='-'?-1:Number(k);
      const b=m==null?Number(k):Number(m);
      assert.equal(o.ratt,points[t.id.slice(2)].every(([x,y])=>a*x+b===y),t.id);
      if(!o.ratt)assert.ok(o.kommentar);
    }
  }
});

test('Omvänd beräkning och korsningar på nivå 1–3',()=>{
  for(const [id,a,b,x,y] of [[677,-2,12,3,2],[713,3,1,5,31],[722,2,5,0,13],[730,-3,4,-2,-8]]){
    assert.deepEqual(answer(id),[a*x+b,(y-b)/a]);
  }
  assert.deepEqual(answer(690),[-8,8/4]);
  assert.deepEqual(answer(741),[-6,-6/2]);
  assert.equal(answer(745),'(4,11)');
  assert.equal(answer(750),(5+4)/(1+2));
  assert.equal(answer(751),(2*3+1+5)/3);
  assert.equal(answer(752),8+(80-62)/((62-44)/3));
  assert.match(task(720).s,/-\\frac\{2\}\{3\}/);
  assert.match(task(749).s,/\\frac\{5\}\{2\}/);
});

test('Nivå 4 och 5 – oberoende lösningar, båda placeringarna och ombytta tabellvärden',()=>{
  const x=(12-3)/(2+1);
  assert.equal(answer(753),'('+x+','+(12-x)+')');
  assert.equal(answer(755),32/(1-36/20));
  assert.equal(answer(758),((5-2)+3)/2);
  for(const [id,k,b] of [[754,-.5,-1+.5*4],[756,(2-8)/4,5],[757,1/2,6/2],[761,(-2-4)/(6-2),7],[764,2,1-2*3+2]]){
    assert.equal(answer(id),k+'*x'+(b>0?'+':'')+b);
  }
  assert.equal(task(759).svarsstruktur,'mängd');
  assert.deepEqual(answer(759),[(6-3)/3,(6+3)/3]);
  const [xs,ys]=rows(task(762).t), intercepts=[];
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
    const v=ys.slice();
    [v[i],v[j]]=[v[j],v[i]];
    const k=(v[1]-v[0])/(xs[1]-xs[0]), b=v[0]-k*xs[0];
    if(xs.every((x,p)=>k*x+b===v[p]))intercepts.push(b);
  }
  assert.deepEqual(intercepts,[answer(762)]);
  const start=answer(763),rate=(35-start)/5;
  assert.equal(2*start+14*rate,86);
});

test('Ma1a växlar mellan givna representationer före räta linjens ekvation',()=>{
  const intro=bank.filter(t=>t.omr==='representationer' && t.kurs.includes('1a'));
  for(const t of intro) {
    assert.doesNotMatch(JSON.stringify(t),/riktningskoefficient|lutning|parallell|linjär|funktionsuttryck|kx\s*\+\s*m/i,t.id);
  }
  for(const id of ['2.74','2.448','6.77','6.81']){
    assert.deepEqual(bank.find(t=>t.id===id).kurs,['1b','1c'],id);
  }
  assert.match(task(750).s,/Pröva samma tal i formeln/);
  assert.deepEqual(rows(task(750).s)[0],[1,2,3,4]);
});

test('Ma1a 2.805–822 har självrättning, ledtråd, fullständig lösning och avsedda verktyg',()=>{
  const graphs=[806,812,814,819,821];
  const calculator=[808,811,822,...graphs];
  const answers=['(3,9)',7.5,[0,4],4,9,2,75,6,7,[-1,3],3,[6,13],2,[-1,2],8,14,11,8];
  answers.forEach((value,i)=>{
    const n=805+i, t=task(n);
    assert.deepEqual(t.kurs,['1a']);
    assert.equal(t.omr,'representationer');
    assert.equal(t.traningsniva,n<814?4:5);
    assert.ok(t.spel && t.självrättning && t.ledtrad);
    assert.ok(t.s.includes('facit-svar') && t.s.includes('facit-steglista'));
    assert.equal(t.geogebra,graphs.includes(n));
    assert.equal(t.miniräknare,calculator.includes(n));
    assert.deepEqual(answer(n),value,t.id);
  });
  const val=[0,1,2,3].filter(x=>new Set([2*x+1,x+1,3*x-1]).size===3);
  assert.deepEqual(val,[answer(815)]);
  assert.deepEqual([-3,-2,-1,0,1,2,3].filter(x=>x*x===x+2),answer(818));
  const price=x=>35+12*x;
  assert.equal(price(answer(822))+price(answer(822)+4),310);
});

test('Skärningspunkterna i de ritade graferna ger rätt svar i 2.812 och 2.821',()=>{
  function intersections(n){
    const [,y0,x0]=task(n).t.match(/M[\d.]+ ([\d.]+)H[\d.]+ M([\d.]+) [\d.]+V15/).map(Number);
    const grid=Array.from(task(n).t.matchAll(/M([\d.]+) 30v/g),m=>Number(m[1]));
    const step=grid[1]-grid[0];
    const [red,blue]=Array.from(task(n).t.matchAll(/<polyline points="([^"]+)"/g),
      m=>m[1].split(' ').map(p=>p.split(',').map(Number)));
    const points=[];
    for(let i=1;i<red.length;i++)for(let j=1;j<blue.length;j++){
      const [[a,b],[c,d]]=red.slice(i-1,i+1), [[e,f],[g,h]]=blue.slice(j-1,j+1);
      const u=(d-b)/(c-a),v=(h-f)/(g-e);
      const x=(f-b+a*u-e*v)/(u-v);
      if(x>=Math.max(a,e)&&x<=Math.min(c,g))points.push([(x-x0)/step,(y0-b-u*(x-a))/step]);
    }
    return points;
  }
  const water=intersections(812);
  assert.deepEqual(water,[[2,4],[9,3]]);
  assert.equal(2*water[1][1],answer(812));
  const coords=intersections(821);
  assert.deepEqual(coords,[[-2,1],[2,1],[5,4]]);
  assert.equal(coords.flat().reduce((a,b)=>a+b),answer(821));
});
