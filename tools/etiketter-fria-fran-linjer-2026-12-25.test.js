// Omgång 275: axeltal och etiketter ligger inte på axeln eller pilen.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const BANK={fy1:las('uppgifter'),mato1:las('uppgiftermato1'),mato2:las('uppgiftermato2')};
const GAMLA={fy1:{'4.220':['114.375,204'],'4.851':['140,210.90169943749473'],'4.1323':['275.9,127.9']},
  mato1:{'1.911':['356,229.0'],'2.93':['107.1,263.8'],'2.103':['32.7,247.8'],'2.651':['107.1,166.1','180.9,232.3'],'3.587':['96.0,74.8'],'3.1184':['227.4,342'],'3.1276':['285,145'],'4.11':['152.8,103.6']},
  mato2:{'2.614':['130.6,104.7'],'2.620':['237.7,146.4'],'2.622':['321.3,224.8'],'2.635':['241.3,204.3'],'4.598':['149.3,175.3']}};

test('etiketterna står kvar på den fria sidan',()=>{
  for(const [kurs,kort] of Object.entries(GAMLA)) for(const [id,lagen] of Object.entries(kort)){
    const alla=JSON.stringify(BANK[kurs].find(q=>q.id===id));
    for(const l of lagen){const [x,y]=l.split(',');assert.doesNotMatch(alla,new RegExp(`<text[^>]*x=\\\\"${x.replace('.','\\.')}\\\\"[^>]* y=\\\\"${y.replace('.','\\.')}\\\\"`),`${kurs} ${id} ${l}`);}
  }
});

test('samma etikett finns en gång per läge i de flyttade figurerna',()=>{
  for(const [kurs,kort] of Object.entries(GAMLA)) for(const id of Object.keys(kort)){
    const q=BANK[kurs].find(q=>q.id===id);
    for(const s of (q.t+q.s).match(/<svg[\s\S]*?<\/svg>/g)||[]){
      const t=[...s.matchAll(/<text(?=[^>]* x="([^"]*)")(?=[^>]* y="([^"]*)")[^>]*>([\s\S]*?)<\/text>/g)].map(m=>m.slice(1).join('|'));
      assert.equal(new Set(t).size,t.length,`${kurs} ${id}`);
    }
  }
});
