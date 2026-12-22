'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];
const arrows=id=>[...fig(id).matchAll(/<line x1="([^"]+)" y1="([^"]+)"[^>]*\/><polygon points="([^,]+),([^ ]+)/g)].map(m=>m.slice(1).map(Number));
const close=(a,b,tol=.001)=>assert.ok(Math.abs(a-b)<tol,a+' ≈ '+b);
test('Vätenivåerna följer energiskalan och övergångarna börjar och slutar på angivna nivåer',()=>{
  const E=[0,-13.6,-3.40,-1.51,-.85];
  for(const [n,hi,from,to] of [[21,4],[309,3,3,2],[311,4,2,4],[326,3,3,2],[327,4,4,2],[526,4,4,3],[527,3],[550,4],[551,3,3,1],[558,2,1,2]]){
    const id='4.'+n;
    const y=[...fig(id).matchAll(/<line x1="(?:88|130)" y1="([\d.]+)" x2="319"/g)].map(m=>+m[1]);
    const lo=hi-y.length+1;
    assert.ok(y.length>=2,id);
    const scale=(y[0]-y.at(-1))/(E[hi]-E[lo]);
    assert.ok(scale>0);
    y.forEach((v,i)=>close(v,y[0]-scale*(E[i+lo]-E[lo]),.02));
    const jumps=arrows(id).filter(([x])=>x===215);
    assert.deepEqual(jumps,from?[[215,y[from-lo],215,y[to-lo]]]:[],id);
    assert.doesNotMatch(fig(id),/>foton</i);
    if([309,311,526,551].includes(n))close(q(id).rättSvar,Math.abs(E[from]-E[to]));
    if([527,550].includes(n)){
      assert.match(q(id).t,/många väteatomer/i);
      assert.equal(q(id).rättSvar,hi*(hi-1)/2);
    }
  }
});
test('Fotoelektroner lämnar den belysta ytan. Delkorten har samma figur',()=>{
  for(const [id,x,y] of [['4.14',82,99],['4.15',80,103]]){
    const [light,electron]=arrows(id);
    assert.deepEqual(light.slice(2),[x,y]);
    assert.deepEqual(electron.slice(0,2),[x,y]);
    assert.ok(light[0]>x && electron[2]>x);
    for(const d of q(id).spelDelar)assert.ok(d.t.includes(fig(id)));
  }
  assert.ok(arrows('4.15')[1][2]<340);
  assert.equal(q('4.19').manuellKomplettering,true);
  assert.equal(arrows('4.19').length,1);
});
test('Diffraktionsstrålarna visar första ordningen och strålarna ryms i bilden',()=>{
  const id='4.516';
  assert.equal(q(id).svarEnhet,'°');
  const rays=arrows(id).slice(1);
  assert.equal(rays.length,2);
  for(const [x,y,X,Y] of rays){
    assert.ok(Y>0 && Y<246);
    close(Math.atan2(Math.abs(Y-y),X-x)*180/Math.PI,q(id).rättSvar);
  }
  close(Math.sin(q(id).rättSvar*Math.PI/180),.10/.20);
});
test('Bohrs modell har en gemensam inledning och bara de formler som behövs',()=>{
  for(const id of ['4.507','4.508','4.509']){
    const t=q(id);
    assert.ok(t.t.startsWith(t.spelIntro));
    assert.doesNotMatch(t.spelIntro,/E_n/);
    for(const d of t.spelDelar){
      assert.equal(d.t.split(t.spelIntro).length,2);
      assert.ok(d.t.startsWith(t.spelIntro+'<p>'));
      assert.doesNotMatch(d.t,/<\/p>[^<]/);
    }
  }
});
