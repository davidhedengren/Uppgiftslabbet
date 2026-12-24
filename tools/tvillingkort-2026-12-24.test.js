// Omgång 206: korten som var kopior av varandra frågar nu olika saker.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const B={ma1:las('uppgifterma1'),mato1:las('uppgiftermato1'),mato2:las('uppgiftermato2')},K=(k,id)=>B[k].find(q=>q.id===id);
const nara=(a,b,m)=>assert.ok(Math.abs(a-b)<1e-6,m+': '+a+' och '+b);
const max=(f,a,b)=>{for(let i=0;i<200;i++){const c=a+(b-a)/3,d=b-(b-a)/3;f(c)<f(d)?a=c:b=d}return (a+b)/2};
const int=(f,a,b)=>{const n=2000,h=(b-a)/n;let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+i*h);return s*h/3};
test('svaren stämmer med uppgifternas egna samband',()=>{
  const A=x=>x*(20-x),P=x=>2*x*(12-x*x),V=r=>r*r*(18-r);
  nara(K('mato1','3.398').rättSvar,A(max(A,0,20))-75,'3.398'); nara(K('mato1','3.868').rättSvar,max(x=>x*(18-x),0,18),'3.868');
  nara(K('mato1','3.401').rättSvar,12-max(P,0,3)**2,'3.401'); nara(K('mato1','3.393').rättSvar,18-max(V,0,18),'3.393');
  nara(int(x=>x+2-x*x,0,2),10/3,'3.323'); assert.equal(K('mato1','3.323').rättSvar,'10/3');
  const [k,m]=K('mato1','3.645').rättSvar; nara(k,3*4-4,'k'); nara(2*k+m,8-8,'m');
  const a=3/Math.sqrt(2); nara(int(x=>2*x,0,a),int(x=>2*x,a,3),'6.09'); assert.equal(K('mato2','6.09').rättSvar,'3/sqrt(2)');
  for(const [x,y] of [[1,20],[4,14],[7,8],[10,2]]) nara(-2*x+22,y,'2.687');
  const G=x=>2*x*(9-x*x); assert.equal(Math.round(100*(G(max(G,0,3))/G(1)-1)),30); assert.match(K('mato1','3.558').s,/cirka 30 % större/);
  const H=x=>x*(96-4*x); nara(H(max(H,0,24)),576,'3.782'); const D=x=>-(x*x+(x*x-3)**2); nara(-D(max(D,1,3)),2.75,'3.402');
});
test('paren har inte längre samma fråga och samma svar',()=>{
  const svar=q=>(q.s.match(/Svar:<\/strong>([\s\S]*?)<\/p>/)||[])[1];
  for(const [a,b] of [['3.20','3.398'],['3.86','3.558'],['3.181','3.401'],['3.153','3.169'],['3.167','3.323'],['3.230','3.393'],['3.386','3.782'],['3.50','3.402'],['2.145','3.69'],['2.150','2.381'],['2.666','2.667'],['3.1050','3.1062'],['2.103','3.645'],['2.69','2.205']]) assert.notEqual(svar(K('mato1',a)),svar(K('mato1',b)),a+' och '+b);
});
