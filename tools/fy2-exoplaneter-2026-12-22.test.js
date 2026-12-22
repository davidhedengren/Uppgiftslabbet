'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];
const points=id=>fig(id).match(/<polyline points="([^"]+)"/)[1].split(' ').map(p=>p.split(',').map(Number));
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-6,a+' ≠ '+b);

test('Planetens och stjärnans radier ger rätt transitdjup',()=>{
  for(const [n,depth] of [[4,1],[320,0.25],[327,0.81],[328,0.36],[329,2.25],[330,0.64],[331,1.44]]){
    const svg=fig('5.'+n);
    const [star,planet]=Array.from(svg.matchAll(/<circle cx="210" cy="112" r="(\d+)"/g),m=>Number(m[1]));
    close(100*(planet/star)**2,depth);
    assert.match(svg,/<line x1="210" y1="112"/);
  }
});

test('Ljuskurvornas minima ger omloppstiderna i facit',()=>{
  for(const [id,days,centres] of [['5.377',16,[3,12.5]],['5.472',32,[4,16,28]]]){
    const xy=points(id);
    const lows=xy.filter(([,y])=>y>xy[0][1]);
    assert.equal(lows.length,2*centres.length);
    const t=centres.map((_,i)=>days*((lows[i*2][0]+lows[i*2+1][0])/2-62)/336);
    t.forEach((v,i)=>close(v,centres[i]));
    close(t[1]-t[0],[].concat(q(id).rättSvar)[0]);
  }
});

test('Ljusminskningen går att läsa av vid rätt höjd',()=>{
  for(const [id,low] of [['5.6','99,19'],['5.378','99,51'],['5.472','99']]){
    const y=Math.max(...points(id).map(p=>p[1]));
    assert.ok(fig(id).includes('y="'+(y+6)+'" fill="#263748" font-family="Arial,sans-serif" font-size="17" text-anchor="end">'+low+'</text>'));
  }
});

test('En period går mellan två nollpassager i samma riktning',()=>{
  for(const [id,days] of [['5.379',10],['5.474',10.5]]){
    const xy=points(id);
    const up=xy.filter(([,y],i)=>y===130&&xy[i+1]?.[1]<130);
    assert.equal(up.length,3);
    close((up[1][0]-up[0][0])*days/336,[].concat(q(id).rättSvar)[0]);
  }
});

test('I 5.44 och 5.50 får varje del bara sina egna mätvärden',()=>{
  for(const [id,left,right] of [['5.44','1,21','1,05'],['5.50','3,5','1,0']]){
    const [a,b]=q(id).spelDelar;
    assert.ok(a.t.includes(left)&&!a.t.includes(right));
    assert.ok(b.t.includes(right)&&!b.t.includes(left));
  }
});
