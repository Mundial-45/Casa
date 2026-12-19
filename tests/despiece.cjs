const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('index.html','utf8');
const sandbox={C:r=>r.c,P:r=>r.p||[],segments3D:(r,l)=>l.segs,solidVolumes:r=>r.objects||[],LN:{red:['Datos','N'],fuerza:['Fuerza','E'],tfria:['Agua','F']},EL:'E',NET:'N',FO:'F'};
const func=name=>vm.runInNewContext('('+html.slice(html.indexOf('function '+name+'('),html.indexOf('\n}',html.indexOf('function '+name+'('))+2)+')',sandbox);
const intervals=func('buildIntervals'),walls=func('wallChecks'),cut=func('stockPlan'),parts=func('workParts');
const line=(id,x,y,z=30,k='fuerza')=>({id,k,laying:'wall',segs:[[[x,0,z],[y,0,z]]]});
const r={w:5,l:4,h:2.6,roof:'plano',c:[line('a',0,300),line('b',450,150),line('c',80,185),line('d',10,200,40),line('e',0,450,30,'red')]};
const spans=intervals(r).merged;
assert.equal(spans.length,3);
assert.equal(spans[0].end-spans[0].start,450);
assert.equal(spans[0].gross,705);
assert.ok(walls(r,spans,{}).every(x=>x.reasons.length>0));
r.objects=[{kind:'Estructura',lo:[20,0,0],hi:[40,30,250],name:'Pilar'}];
const review=walls(r,spans,{material0:1,depth0:12,width0:25,thick0:120});
assert.ok(review[0].reasons.some(x=>x.includes('Pilar')));
assert.ok(review[0].reasons.some(x=>x.includes('Profundidad')));
assert.ok(review[1].reasons.some(x=>x.includes('forjado')));
assert.ok(walls(r,spans,{material0:2})[0].reasons.some(x=>x.includes('No autorizar rozas')));
const samples={c:[line('1',0,300),line('2',0,450)]};
const plan=cut(samples,{stock:2,profile_fuerza:20,kerf:2})[0];
assert.equal(plan.count,4);
assert.equal(plan.full,3);
assert.equal(plan.saved,1);
assert.equal(plan.bins[0].left,498);
assert.equal(cut(samples,{stock:2}).length,2);
assert.equal(cut(samples,{stock:0}).length,0);
for(let mm=251;mm<=4400;mm+=67){
 const list=cut(r,{stock:mm/1000,profile_fuerza:16,kerf:3});
 for(const g of list){
  assert.ok(g.count<=g.straight);
  let length=g.full*mm;
  for(const bin of g.bins){
   const sum=bin.pieces.reduce((n,p)=>p.mm+n,0);
   assert.ok(bin.left>=0);
   assert.equal(bin.left+sum+3*(bin.pieces.length-1),mm);
   length+=sum;
  }
  assert.equal(length,g.total);
 }
}
const pipes={c:[line('1',0,100,30,'tfria'),line('2',100,200,30,'tfria'),{id:'3',k:'tfria',segs:[[[100,0,30],[100,0,60]]]}]};
assert.equal(parts(pipes,{}).find(x=>x.k==='teetfria').q,1);
pipes.c.pop();
assert.ok(!parts(pipes,{}).some(x=>x.k==='teetfria'));
console.log('OK · solapes, familias, cotas, pilares, rozas, cortes, invariantes de longitud y tes');
