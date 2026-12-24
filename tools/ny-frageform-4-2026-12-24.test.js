// Omgång 196: sex mängdkort har fått en egen fråga. Svaren räknas om ur frågans tal.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const M=las('uppgiftermato1'),F=las('uppgiftermatf1'),m=id=>M.find(q=>q.id===id);
test('svaren stämmer med frågans tal',()=>{
  assert.equal(m('3.858').rättSvar,14*2);
  assert.equal(m('2.756').rättSvar,8*25+5-16*5*5);
  assert.equal(m('3.866').rättSvar,0);
  assert.equal(m('3.915').rättSvar,(2/2)**2);
  const a=m('1.64').rättSvar; assert.equal(a-2,3*a-8);
  for(let n=0;n<5;n++) assert.equal((3*(7*n+5)+2)%7,F.find(q=>q.id==='2.565').rättSvar);
});
test('korten ställer inte längre samma fråga som grannarna',()=>{
  assert.match(m('3.858').t,/parallell med linjen/); assert.match(m('2.756').t,/y=80x\+m/); assert.match(m('3.866').t,/extrempunkter har/);
  assert.match(m('3.915').t,/precis ett nollställe/); assert.match(m('1.64').t,/kontinuerlig för alla/);
  for(const id of ['3.858','2.756']) assert.match(m(id).t,/<svg/);
});
