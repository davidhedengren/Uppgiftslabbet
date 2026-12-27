'use strict';
const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs');
const s=fs.readFileSync('uppgifterai.js','utf8');
const bank=JSON.parse(s.slice(s.indexOf('['),s.lastIndexOf(']')+1));
const task=n=>bank.find(x=>x.id==='4.'+n);
const svg=n=>task(n).t.split('<svg')[1];
const check=(n,value)=>assert.equal(task(n).rättSvar,value,'4.'+n);
const numbers=n=>Array.from(svg(n).matchAll(/<text [^>]+>(?:[→↑↓←] )?(−?\d+)<\/text>/g),m=>Number(m[1].replace('−','-')));
const sum=xs=>xs.reduce((a,b)=>a+b,0);

test('80 fristående figurer med textalternativ, facit och huvudräkning',()=>{
  for(let n=181;n<=260;n++){
    const t=task(n);
    assert.ok(t.spel && t.självrättning && !t.spelDelar && t.ledtrad,t.id);
    assert.ok(t.miniräknare===false && t.geogebra===false && [1,2,3].includes(t.traningsniva),t.id);
    assert.match(t.t,/<svg .*role="img" aria-label="[^"]+" viewBox=/);
    assert.equal(t.svarstyp,'numeriskt');assert.equal(t.tolerans,0);
    assert.ok(t.s.includes('<strong>Svar:</strong> '+String(t.rättSvar).replace('-','−')),t.id);
  }
});

test('Beräkna klasser från punktens läge och den ritade gränsen',()=>{
  for(let n=181;n<=200;n++){
    const g=svg(n);
    const [,x,y,u,v]=g.match(/<line x1="(\d+)" y1="(\d+)" x2="(\d+)" y2="(\d+)"/).map(Number);
    const left=Number(g.match(/>Klass (\d)</)[1]);
    const pred=(a,b)=>{
      const d=((a-x)*(v-y)-(b-y)*(u-x))/Math.hypot(u-x,v-y);
      assert.ok(Math.abs(d)>16,'För nära gränsen i 4.'+n);
      return d<0?left:1-left;
    };
    const circles=Array.from(g.matchAll(/<circle cx="(\d+)" cy="(\d+)" r="(?:13|7)"/g),m=>pred(+m[1],+m[2]));
    if(n<=190){
      check(n,n<=186?circles[0]:circles.filter(c=>c===n%2).length);
      continue;
    }
    const squares=Array.from(g.matchAll(/<rect x="(\d+)" y="(\d+)" width="16"/g),m=>pred(+m[1]+8,+m[2]+8));
    assert.equal(circles.length+squares.length,5);
    const fp=sum(circles),fn=squares.length-sum(squares),wrong=fp+fn,right=5-wrong;
    check(n,[fp,fn,wrong,right,fp,fn,wrong,right,right*20,right*20][n-191]);
  }
});

test('Drag, vägval och kostnad även för sista steget',()=>{
  for(let n=201;n<=210;n++){
    const a=numbers(n),sorted=[...a].sort((a,b)=>b-a);
    assert.equal(a.length,4);
    check(n,[a[0],a[2],sorted[0],sorted[0],sorted[0],a[3]-a[0],a.filter(v=>v>5).length,Math.max(...a.slice(1)),sorted[0]-sorted[1],sorted[0]-sorted[3]][n-201]);
  }
  for(let n=211;n<=220;n++){
    const a=numbers(n),cost=4*Number(task(n).t.match(/pil kostar (\d+)/)?.[1]||0);
    assert.equal(a.length,6);
    const A=sum(a.slice(0,3))-cost,B=sum(a.slice(3))-cost;
    check(n,[A,B,A,Math.max(A,B),A-B,B-A,A,B,Math.max(A,B),B][n-211]);
  }
});

test('Pixelvärden, filterprodukter och vikter inklusive ReLU',()=>{
  for(let n=221;n<=225;n++){
    const a=numbers(n);
    assert.equal(a.length,9);
    check(n,[a[4],Math.max(...a),Math.min(...a),a.filter(v=>v===255).length,Math.max(...a)-Math.min(...a)][n-221]);
  }
  for(let n=226;n<=230;n++){
    const a=numbers(n);
    assert.equal(a.length,8);
    check(n,sum(a.slice(0,4).map((v,i)=>v*a[i+4])));
  }
  for(let n=231;n<=240;n++){
    const [x,w,y,v,b]=numbers(n),z=x*w+y*v+b;
    check(n,n===231?x*w:n===232?y*v:n<=236?z:Math.max(0,z));
  }
});

test('Stapellängder, ordfrekvenser, utjämning och poäng för skräppost',()=>{
  for(let n=241;n<=250;n++){
    const a=numbers(n),[x,y,z]=a;
    const bars=Array.from(svg(n).matchAll(/<rect [^>]*width="(\d+)" height="26"/g),m=>+m[1]/16);
    assert.deepEqual(bars,a);
    check(n,[y,Math.max(...a),x+y,y-x,sum(a),100*x/sum(a),100*y/sum(a),100*z/sum(a),100*(x+y)/sum(a),[x,y+2,z].filter(v=>v===Math.max(x,y+2,z)).length][n-241]);
  }
  for(let n=251;n<=260;n++){
    const [a,b,c,d,e,f]=numbers(n),spam=a+c+e,other=b+d+f;
    check(n,[a,d,a-b,100*f/other,100*c/spam,a+1,other+3,100*(a+1)/(spam+3),a*c,b*f-a*e][n-251]);
  }
});
