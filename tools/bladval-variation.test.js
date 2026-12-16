'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const {dra, ersätt, familj} = require('../bladval');
const {nyckel} = require('./variantnyckel');
const rnd = seed => () => ((seed = (Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const fråga = (i,ord,extra={}) => ({id:String(i),kap:1,omr:'index',familj:'Index',niva:'E',
  t:'<p>Beräkna '+ord+' för '+i+' år.</p>',...extra});
const val = antal => ({antal,profil:'varierad',längd:'alla'});
const mallar = lista => lista.map(x=>nyckel(x.t));

test('olika tal räcker inte för variation, men mängdträning får upprepa',()=>{
  const pool = [fråga(1,'priset'),fråga(2,'priset'),fråga(3,'priset'),fråga(4,'ökningen'),fråga(5,'kostnaden')];
  let upprepning=false;
  for(let i=0;i<50;i++){
    assert.equal(new Set(mallar(dra(pool,val(3),[],new Map(),rnd(i)))).size,3);
    const rutin = dra(pool,{...val(3),profil:'rutin'},[],new Map(),rnd(i));
    if(new Set(mallar(rutin)).size<3) upprepning=true;
  }
  assert.ok(upprepning);
});

test('exakta kvoter, låsta platser och minst tre mellanrum när det finns plats',()=>{
  const pool=Array.from({length:8},(_,i)=>fråga(i,['hyran','priset','lönen','index'][i%4],{niva:i<4?'E':'C'}));
  const tidigare=[{...pool[0],_bladLåst:true}];
  const krav={...val(8),nivåantal:[4,4,0],familjer:new Map([[familj(pool[0]),8]])};
  for(let i=0;i<30;i++){
    const ut=dra(pool,krav,tidigare,new Map(),rnd(i));
    assert.equal(ut[0],tidigare[0]);
    assert.equal(ut.filter(x=>x.niva==='C').length,4);
    assert.equal(new Set(ut.map(x=>x.id)).size,8);
    mallar(ut).forEach((m,j,alla)=>assert.ok(!alla.slice(j+1,j+4).includes(m)));
  }
});

test('ett litet urval får återanvända mallen men varje id används bara en gång',()=>{
  const pool=[fråga(1,'priset'),fråga(2,'priset'),fråga(3,'priset')];
  const ut=dra(pool,val(3));
  assert.equal(new Set(ut.map(x=>x.id)).size,3);
  assert.throws(()=>dra(pool,val(4)),/för få/);
  const fasta=ut.map(x=>({...x,_bladLåst:true}));
  assert.deepEqual(dra(pool,val(3),fasta),fasta);
});

test('föregående förslag, byte och omredigerad text räknas vid nästa dragning',()=>{
  const a=fråga(1,'priset',{typ:'pris'}), b=fråga(2,'priset',{typ:'pris'}), c=fråga(3,'lönen',{typ:'lön'});
  const pool=[a,b,c];
  assert.equal(dra(pool,val(1),[a],new Map([[a.id,1]]))[0],c);
  assert.equal(ersätt(pool,[a],0,new Map(),'alla'),c);
  assert.equal(ersätt(pool,[a],0,new Map(),'alla',rnd(1),null,'rutin'),b);
  assert.equal(ersätt(pool,[a,c],0,new Map(),'alla'),b);
  a.t = c.t;
  assert.equal(dra(pool,val(1),[a],new Map([[a.id,1]]))[0],b);
});

test('Ma1, två åttablad ur samma område med hundra slumpfrön',()=>{
  const window={};
  require('node:vm').runInNewContext(require('node:fs').readFileSync(require.resolve('../uppgifterma1.js'),'utf8'),{window});
  for(const omr of ['index','avrundning','tiopotenser_prefix','brakrakning','linjara_ekvationer']){
    const pool=window.BANKMA1.filter(x=>x.omr===omr);
    assert.ok(new Set(mallar(pool)).size>=16);
    for(let i=0;i<100;i++){
      const slump=rnd(85061+i*439);
      const a=dra(pool,val(8),[],new Map(),slump);
      const b=dra(pool,val(8),a,new Map(a.map(x=>[x.id,1])),slump);
      assert.equal(new Set(mallar([...a,...b])).size,16,omr+' frö '+i);
    }
  }
});


test('olika situationer när metoden är densamma',()=>{
  const pool=['En cyklist kör till skolan. Beräkna tiden.', 'En cyklist kör till affären. Beräkna sträckan.',
    'En simmare tränar i bassängen. Beräkna farten.'].map((t,i)=>fråga(i,'',{t}));
  for (let i=0;i<20;i++) assert.ok(dra(pool,val(2),[],new Map(),rnd(i)).includes(pool[2]));
});
