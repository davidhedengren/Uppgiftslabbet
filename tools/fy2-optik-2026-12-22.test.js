'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];
const rays=id=>[...fig(id).matchAll(/<line x1="([^"]+)" y1="([^"]+)" x2="([^"]+)" y2="([^"]+)" stroke="[^"]+" stroke-width="2.7"\/>/g)].map(m=>m.slice(1).map(Number));
const near=(x,y,tol=1e-4)=>assert.ok(Math.abs(x-y)<tol, x+' ≈ '+y);
const angle=([x,y,X,Y])=>Math.atan2(Math.abs(X-x),Math.abs(Y-y));

test('Infallsvinkeln stämmer med Snells lag utan att visa svaret',()=>{
  for(const [id,n1,n2,i] of [['4.10',1,1.5,30],['4.55',1.33,1,25]]){
    const [a]=rays(id);
    assert.equal(rays(id).length,1);
    assert.deepEqual(a.slice(2),[210,130]);
    near(angle(a)*180/Math.PI,i,.001);
    near(Math.asin(n1*Math.sin(angle(a))/n2)*180/Math.PI,q(id).rättSvar,.5);
  }
  const [a,b]=rays('4.25');
  near(angle(a),angle(b));
  assert.ok(angle(a)>Math.asin(1.46/1.48));
  assert.equal(a[3],65);
  assert.deepEqual(a.slice(2),b.slice(0,2));
});

test('Snells fönster, cylinderns båge och ljusvägen från fisken',()=>{
  const [l,r]=rays('4.12');
  near(angle(l),Math.asin(1/1.33));
  near((angle(l)+angle(r))*180/Math.PI,q('4.12').rättSvar,.01);
  assert.match(q('4.12').s,/48,75° mot normalen/);
  const [laser]=rays('4.396');
  near(angle(laser)*1.1,1.09);
  near(1.33*Math.sin(angle(laser)),q('4.396').rättSvar);
  const [water,air]=rays('4.403');
  assert.ok(water[1]>water[3] && air[1]>air[3]);
  assert.deepEqual(water.slice(2),air.slice(0,2));
  near(1.33*Math.sin(angle(water)),Math.sin(angle(air)));
  near((water[0]-air[2])*.52/(air[1]-air[3]),q('4.403').rättSvar);
});

test('Skålen sedd från samma läge med och utan vatten',()=>{
  const [empty,eye1,full,eye2]=rays('4.399');
  near(angle(eye1),angle(eye2));
  near(angle(empty),angle(eye1));
  near(Math.sin(angle(eye1)),1.33*Math.sin(angle(full)));
  near(empty[0]-empty[2],2*(full[0]-full[2]));
  near(4*(empty[1]-empty[3])/(empty[0]-empty[2]),q('4.399').rättSvar);
});

test('Gitter – en vinkel mot centrum eller hela vinkeln mellan första ordningarna',()=>{
  for(const [id,sin] of [['4.319',.6/q('4.319').rättSvar],['4.332',632/2000],['4.333',450*1200/1e6]]){
    const [a,b]=rays(id).slice(-2);
    near(angle(a),angle(b));
    near(Math.cos(angle(a)),sin);
    if(id==='4.333'){
      near((Math.PI-angle(a)-angle(b))*180/Math.PI,q(id).rättSvar,.001);
      const arc=fig(id).match(/M([\d.]+) ([\d.]+) A61 61 0 0 1 ([\d.]+) ([\d.]+)/);
      assert.ok(+arc[2]<126 && +arc[4]>126);
    }
  }
});

test('Korten med självbedömning har kvar frågan som kräver ett resonemang',()=>{
  for(const id of ['4.10','4.12','4.25','4.55']){
    assert.equal(q(id).manuellKomplettering,true,id);
    assert.match(q(id).t,/Bryts strålen mot eller från normalen|Förklara också varför|Varför måste manteln/);
  }
});
