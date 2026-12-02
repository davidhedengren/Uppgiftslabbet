// Fy1 3.634, 3.635, 3.673, 3.714, 3.716: tyngdkraftspilen börjar i lådans tyngdpunkt (felrapport 2026-12-02 08:58).
// Logg: agent/FELRAPPORTER_2026-12-02_0858.md
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifter.js','utf8'),c);const B=c.window.BANK;
const strangar=v=>typeof v==='string'?[v]:Array.isArray(v)?v.flatMap(strangar):v&&typeof v==='object'?Object.values(v).flatMap(strangar):[];
test('Tyngdkraften i lådans tyngdpunkt i alla figurer med roterad låda',()=>{
  let n=0;
  for(const u of B) for(const sv of strangar(u).flatMap(s=>s.match(/<svg[\s\S]*?<\/svg>/g)||[])){
    const m=sv.match(/<g transform="rotate\((-?[\d.]+) ([\d.]+) ([\d.]+)\)"><rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"[^>]*\/><\/g><line x1="([\d.]+)" y1="([\d.]+)"/);
    if(!m)continue;const [a,px,py,x,y,w,h,lx,ly]=m.slice(1).map(Number),r=a*Math.PI/180,dx=x+w/2-px,dy=y+h/2-py;
    const tx=px+dx*Math.cos(r)-dy*Math.sin(r),ty=py+dx*Math.sin(r)+dy*Math.cos(r);
    assert.ok(Math.abs(lx-tx)<0.1&&Math.abs(ly-ty)<0.2,`${u.id}: pilen i (${lx}, ${ly}), tyngdpunkten i (${tx.toFixed(1)}, ${ty.toFixed(1)})`);n++;
  }
  assert.ok(n>=5,'figurerna hittades inte');
});
