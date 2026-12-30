"""Rebuild each standalone, fully offline lab. Run with Python 3 from this directory."""
import json, html, pathlib
P=pathlib.Path
entries=json.loads(P('entries.json').read_text())
labs=[]
def add(prompt,controls,formula,tests):
    labs.append((prompt,controls,formula,tests))
add('Compare difference orders in a cyclic group. If every pair has order above a threshold, how many distinct bins are needed?', [('Order N',8,108,60),('Last multiple r',1,7,7)],"""
const orders=range(1,b).map(d=>a/gcd(a,d)),m=Math.min(...orders)
return [m+' is the smallest order', 'N/r = '+fmt(a/b)+'. The bound is '+(m*b===a?'exact because r divides N.':'strict because r does not divide N.'),['Distance d','gcd(N,d)','Order of difference'],orders.map((v,i)=>[i+1,gcd(a,i+1),v]),m]
""","for(let n=8;n<=108;n++)for(let r=1;r<=7;r++){const v=run(n,r)[4];assert(v*r>=n);assert.equal(v*r===n,n%r===0)}")
add('Each allowed value is a real sum of two unit vectors. Decide which sums can come from two roots of unity.',[('Case · 1, √2, 3/2, 2',1,4,2)],"""
const c=[1,Math.SQRT2,1.5,2][a-1],n=[2,2,0,1][a-1]
return [n+' maximal '+(n===1?'curve':'curves'),['Angles ±π/3 give sixth roots.','Angles ±π/4 give eighth roots.','A rational algebraic integer cannot equal 3/2.','Tangency gives only (1,1).'][a-1],['Sum','Real part','Absolute imaginary part'],[[['1','√2','3/2','2'][a-1],fmt(c/2),fmt(Math.sqrt(1-c*c/4))]],n]
""","assert.deepEqual(range(1,4).map(i=>run(i,0)[4]),[2,2,0,1])")
add('Test every reduced rational input of bounded height. Toggle the second chart to add the points at infinity. The proof of completeness uses descent.',[('Height H',1,45,8),('Second chart · 0 off, 1 on',0,1,1)],"""
const rows=[];let count=0
for(let d=1;d<=a;d++)for(let n=-a;n<=a;n++){if(gcd(Math.abs(n),d)!==1)continue
count++;const s=BigInt(n)**8n+BigInt(d)**8n;let lo=0n,hi=BigInt(a)**4n*2n+1n
while(hi-lo>1n){let m=(lo+hi)/2n;if(m*m<=s)lo=m;else hi=m}
if(lo*lo===s)for(let sign of [1n,-1n])rows.push(['x, y',n+'/'+d,String(sign*lo)+'/'+d**4])}
if(b)rows.push(['u, v','0','1'],['u, v','0','−1'])
return [rows.length+' displayed points',count+' rational inputs checked exactly with integer arithmetic. A finite scan alone gives no stopping rule.',['Chart','First','Second'],rows,rows.length]
""","for(const h of [1,5,19,45])for(const b of [0,1])assert.equal(run(h,b)[4],2+2*b)")
add('Blow up one grid point. Count every primitive integer direction up to sign. The chosen grid size is hypothetical.',[('Points on the curve',1,20,3),('Direction height H',1,35,4)],"""
const rows=[];for(let s=0;s<=b;s++)for(let t=-b;t<=b;t++)if(gcd(s,Math.abs(t))===1&&(s||t>0))rows.push([s,t,s?fmt(t/s):'vertical'])
return [(a*a-1+rows.length)+' displayed points',(a*a-1)+' off the line and '+rows.length+' on it. Showing the first twelve directions.',['s','t','slope'],rows.slice(0,12),rows.length]
""","for(let h=1;h<=30;h++)assert.equal(run(3,h)[4],4*range(1,h).reduce((s,k)=>s+range(1,k).filter(j=>gcd(j,k)===1).length,0))")
add('Test the monomials 1, x, y, x² on powers of diag(2,b). See what happens when two bases coincide.',[('Second base b',3,4,3),('Sampling stride',1,8,2)],"""
let v=[1n,2n,BigInt(a),4n].map(x=>x**BigInt(b)),d=1n
for(let i=0;i<4;i++)for(let j=0;j<i;j++)d*=v[i]-v[j]
return [d===0n?'Singular test':'Four independent tests','Exact determinant = '+d+'. Distinctness for this list alone does not prove density.',['n','1','x','y','x²'],range(0,3).map(k=>[k*b,...v.map(t=>String(t**BigInt(k)))]),d]
""","for(let b=1;b<=8;b++){assert.equal(run(4,b)[4],0n);assert(run(3,b)[4]>0n)}")
add('Track a graph through complex conjugation and recover its class by pairing with complementary hyperplane powers.',[('Degree d',1,14,3),('Conjugate · 0 no, 1 yes',0,1,0)],"""
return ['Class coefficients ('+a*a+', '+a+', 1)','Over [1 : 1 : 1] the image is [1 : '+(b?'−i':'i')+' : 1]. The degree is unchanged.',['Test','Measurement','Coefficient of'],[['h²',1,'k²'],['hk',a,'hk'],['k²',a*a,'h²']],a*a]
""","for(let d=1;d<=14;d++){assert.deepEqual(run(d,0)[3],run(d,1)[3]);assert.equal(run(d,0)[4],d*d)}")
add('Track the marked divisor across the two resolutions. At zero the canonical class alone gives a flop.',[('Boundary in hundredths',0,99,45)],"""
let t=a/100
return [t?'One negative direction':'Both degrees vanish','Boundary b = '+t+'. Smooth boundary and b < 1 keep this model klt.',['Resolution','D degree','K + bD degree'],[['Column',-1,-t],['Row',1,t]],t]
""","for(let n=0;n<=99;n++){const r=run(n,0)[3];assert.equal(r[0][2]+r[1][2],0);assert.equal(r[0][2]<0,n>0)}")
add('Test the mass derivative at one sphere. Fix v = 5/4 and energy density μ = 2. Change w = rb and the radial current J independently.',[('w in quarters',-8,8,3),('J in quarters',-8,8,8)],"""
let v=1.25,w=a/4,j=b/4,u=2*v-w*j,l=2*(v-Math.abs(w))
return ['2M′ / r² = '+u,Math.abs(w)<v?'Strictly untrapped. Every allowed current gives positive derivative.':'At or beyond the strict boundary. Test both current signs.',['w','J','Minimum over J'],[[w,j,l]],u]
""","for(let a=-8;a<=8;a++)for(let b=-8;b<=8;b++){let v=run(a,b)[4];assert(v>=run(a,b)[3][0][2]);if(Math.abs(a)<5)assert(v>0)}")
add('Apply the plane map and reverse it. Compare the three-dimensional map on page 3, whose three displayed inputs collide.',[('Input x',-6,6,2),('Input y',-6,6,-3)],"""
let s=b+a*a,t=3*a+s**3,x=(t-s**3)/3
const rows=[-1,0,1].map(i=>{let y=-1.5*i,z=(27*i*i-1)/4,h=1+i*y,k=4+3*i*y;return [i,y,z,[h**3*z+y*y*h*k,y+3*i*h*h*z+3*i*y*y*k,2*i-3*i*i*y-i**3*z].join(', ')]})
return ['Plane output ('+s+', '+t+')','The inverse recovers ('+x+', '+(s-x*x)+'). The table below uses the separate 3D map.',['X','Y','Z','3D image'],rows,[x,s-x*x]]
""","for(let a=-6;a<=6;a++)for(let b=-6;b<=6;b++){let r=run(a,b);assert.deepEqual(r[4],[a,b]);assert(r[3].every(e=>e[3]==='-0.25, 0, 0'))}")
add('Choose two erased rows. The decoder sees only the six survivors. Use a different second index if both are the same.',[('First erased row',1,8,3),('Second erased row',1,8,6)],"""
if(a===b)return ['Select two different rows','Both controls point at row '+a+'.',['Row'],[],null]
let H=[[1]];while(H.length<8)H=H.map(r=>r.concat(r)).concat(H.map(r=>r.concat(r.map(t=>-t))))
let A=H.filter((r,i)=>i+1!==a&&i+1!==b)
const B=range(0,7).map(i=>range(0,7).map(j=>8*Number(i===j)-A.reduce((s,r)=>s+r[i]*r[j],0)))
const j=B[0].indexOf(0)
const u=B[0].map((t,k)=>(t+B[j][k])/2),v=B[0].map((t,k)=>(t-B[j][k])/2)
const C=[...A,u,v],good=C.every((r,i)=>r.every(t=>Math.abs(t)===1)&&C.every((s,j)=>r.reduce((z,w,k)=>z+w*s[k],0)===(i===j?8:0)))
return [good?'All 64 Gram entries pass':'Check failed','Reference columns 1 and '+(j+1)+'. Rows U and V are the reconstructed pair.',['Row','Signs'],C.map((r,i)=>[i<6?'Kept '+(i+1):i===6?'U':'V',r.map(x=>x===1?'+':'−').join(' ')]),good]
""","for(let i=1;i<=8;i++)for(let j=1;j<=8;j++)assert.equal(run(i,j)[4],i===j?null:true)")
add('The square uses operations 1–4 for rotations and 5–8 for reflections. The fifth roots use only the four choices of multiplier. Try to fix two labels.',[('Family · 0 radical, 1 cyclotomic',0,1,0),('Operation number',1,8,5)],"""
let k=(b-1)%4
if(a&&b>4)return ['Only four operations','Choose operation 1 to 4 for this quartic.',['Label'],[],null]
const f=j=>a?(k+1)*j%5:(k+(b>4?-j:j)+4)%4,labels=a?[1,2,3,4]:[0,1,2,3],perm=labels.map(f)
let order=1,q=perm;while(q.some((x,i)=>x!==labels[i])&&order<8){q=q.map(f);order++}
return ['Order '+order+' · '+labels.filter(x=>f(x)===x).length+' fixed',a?'Multiply exponents by '+(k+1)+' modulo 5.':'Send j to '+k+(b>4?' − j':' + j')+' modulo 4.',['Label','Image','Second image'],labels.map(j=>[j,f(j),f(f(j))]),perm.join('')]
""","for(const f of [0,1]){let n=f?4:8;assert.equal(new Set(range(1,n).map(i=>run(f,i)[4])).size,n)}")
add('Multiply by 1 + √2 repeatedly. The sign comes from the exact integer norm. The positive scaled product uses a stable reciprocal.',[('Pell step',3,65,5)],"""
let p=1n,q=0n,rows=[]
for(let j=1;j<=a;j++){[p,q]=[p+2n*q,p+q];if(j>=3&&j>a-6){let u=Number(p)/Number(q)+Math.SQRT2
rows.push([j,String(5n*q),String(p*p-2n*q*q),fmt(375/(u*u))])}}
return ['Scaled limit 375/8 = 46.875','The last column is n times the Littlewood product, computed without subtracting almost equal values.',['j','n','norm','nP(n)'],rows,p*p-2n*q*q]
""","for(let j=3;j<=65;j++)assert.equal(run(j,0)[4],j%2?-1n:1n)")
add('Double k and track the largest radius and the total cost. The values in the table are numerical evaluations of the proved formulas.',[('Power k',1,80,9),('Family · 0 binomial, 1 golden',0,1,0)],"""
const m=b?(1+Math.sqrt(5))/2:2
return ['Measure = '+fmt(m),b?'x²ᵏ − xᵏ − 1 has k outside roots and k inside.':'Every root of xᵏ − 2 lies outside the circle.',['k','Largest radius','Charged roots','Log measure'],[a,2*a,4*a,8*a].map(j=>[j,fmt(m**(1/j)),j,fmt(j*Math.log(m**(1/j)))]),m]
""","for(let k=1;k<=80;k++)for(let f=0;f<2;f++){let z=run(k,f);for(let r of z[3])assert(Math.abs(Number(r[3])-Math.log(z[4]))<1e-6)}")
add('Count actual prime values of n² + 1 for positive n up to the cutoff. The last column is a conditional limiting share, never a prediction of exact counts.',[('Cutoff X',10,1600,250),('Modulus index · 2, 3, 5, 13',1,4,3)],"""
const p=[2,3,5,13][b-1],counts=Array(p).fill(0),blocked=counts.map((_,r)=>(r*r+1)%p===0)
for(let n=1;n<=a;n++)if(prime(n*n+1))counts[n%p]++
const total=counts.reduce((s,c)=>s+c,0),k=blocked.filter(v=>!v).length
return [total+' prime values · modulus '+p,k+' allowed classes. A prime equal to the modulus can occur even in a blocked class.',['Residue','Count','Actual share','Predicted limit'],counts.map((c,i)=>[i,c,fmt(c/total),blocked[i]?'0':'1/'+k]),counts]
""","for(let b=1;b<=4;b++){let r=run(1600,b)[4],p=r.length;for(let i=0;i<p;i++)if((i*i+1)%p===0)assert.equal(r[i],Number(i*i+1===p))}assert.deepEqual(run(10,3)[4],[1,2,1,0,1])")
add('Sum the worst reduced-class errors for the odd moduli in the upper half that survive the cutoff. This is a subtotal, not the full conjectural sum.',[('Maximum x',10,460,100),('Exponent in hundredths',50,100,100)],"""
const ps=range(2,a).filter(prime),cut=Math.floor(a**(b/100)+1e-10),rows=[];let total=0
for(let q=Math.floor(a/2)+1;q<=cut;q++){if(q%2===0)continue
const counts=Array(q).fill(0);for(let p of ps)counts[p%q]++
let c=counts.filter((x,i)=>gcd(i,q)===1),avg=ps.length/c.length,e=Math.max(...c.map(x=>Math.abs(x-avg)))
rows.push([q,counts[1],counts[2],fmt(e)]);total+=e}
return ['Subtotal '+fmt(total),'Cutoff '+cut+'. There are '+rows.length+' tested moduli giving a lower bound of '+rows.length/2+'. Up to twelve rows shown.',['q','Class 1','Class 2','Max error'],rows.slice(0,12),[total,rows.length]]
""","for(let x=10;x<=460;x+=7)for(let b of [50, 90, 99,100]){const [s,n]=run(x,b)[4];assert(s>=n/2-1e-8);if(b===100)assert(n>=x/4-1)}")
assert len(entries)==len(labs)==15
common="""
const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i)
const fmt=x=>Number(x.toPrecision(8)).toString()
function gcd(x,y){while(y)[x,y]=[y,x%y];return x}
function prime(n){if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true}
"""
tests="""const fs=require('node:fs'),assert=require('node:assert/strict');
function check(id,test){
 const html=fs.readFileSync(id+'/Lab.html','utf8')
 const code=[...html.matchAll(/<script>([\\s\\S]*?)<\\/script>/g)].map(m=>m[1])
 assert.equal(code.length,2)
 const inputs=[...html.matchAll(/<input type="range" min="(-?\\d+)" max="(-?\\d+)" value="(-?\\d+)"/g)].map(m=>({value:m[3]}))
 const doc={querySelectorAll:()=>inputs,getElementById:()=>({})}
 const c=new Function('document',code.join('\\n')+';return {run,range,gcd,prime}')(doc)
 test(c)
 console.log(id+' passed')
}
"""
tpl="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>@title</title>
<style>*{box-sizing:border-box}body{background:#f7f6ef;color:#162e43;font:17px/1.55 system-ui,sans-serif;margin:0}
main{margin:auto;max-width:800px;padding:clamp(18px,5vw,56px)}h1{font:normal clamp(2.3rem,5vw,3.7rem)/1.04 Georgia,serif;margin:24px 0}header{font-size:13px;letter-spacing:.09em;color:#00655f;border-bottom:2px solid;padding-bottom:14px;font-weight:bold}
label{display:block;color:#08564f;font-weight:600;margin-top:22px}output{float:right;color:#974320;font-variant-numeric:tabular-nums}input{width:100%;accent-color:#00655f}
section{border-left:4px solid #00746a;background:#e4efeb;padding:18px 20px;margin:28px 0 15px;overflow-wrap:anywhere}h2{font-size:22px;margin:0 0 6px}section p{margin:0}table{border-collapse:collapse;width:100%;text-align:left;font-variant-numeric:tabular-nums}th{background:#19374a;color:white}td,th{padding:9px 12px;white-space:nowrap}tr:nth-child(even){background:#e8edea}div{overflow:auto}footer{font-size:13px;margin-top:30px;color:#40576a}a{color:#00655f}</style>
<main><header>@id &nbsp; / &nbsp; INTERACTIVE EXPERIMENT</header><h1>@title</h1><p>@prompt</p>@inputs
<section aria-live="polite"><h2 id="result"></h2><p id="note"></p></section><div><table id="readings"></table></div>
<footer><a href="Essay.pdf">Read the argument</a> &nbsp; · &nbsp; <a href="@url">MathDB problem</a><p>Yuqi Meng directed publication. ChatGPT generated the experiment. Version 1.0.0 · Exposition only.</p></footer></main>
<script>@common
function run(a,b){@formula}
</script>
<script>
const controls=[...document.querySelectorAll('input')],outputs=[...document.querySelectorAll('output')],get=id=>document.getElementById(id)
function refresh(){
const [title,explain,headers,rows]=run(+controls[0].value,controls[1]?+controls[1].value:0)
outputs.forEach((e,i)=>e.value=controls[i].value)
get('result').textContent=title;get('note').textContent=explain
get('readings').innerHTML='<thead><tr>'+headers.map(h=>'<th>'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(c=>'<td>'+c+'</td>').join('')+'</tr>').join('')+'</tbody>'
}
controls.forEach(c=>c.oninput=refresh);refresh()
</script></html>"""
for e,(prompt,controls,formula,test) in zip(entries,labs):
 inputs=''.join(f'<label>{html.escape(name)} <output>{v}</output><input type="range" min="{a}" max="{b}" value="{v}"></label>' for name,a,b,v in controls)
 page=tpl
 for k,v in dict(id=e['id'],title=html.escape(e['title']),url=e['url'],prompt=html.escape(prompt),inputs=inputs,common=common,formula=formula).items():page=page.replace('@'+k,v)
 P(e['id'],'Lab.html').write_text(page+'\n')
 tests+="check('"+e['id']+"',({run,range,gcd,prime})=>{"+test+"})\n"
P('test.cjs').write_text(tests)
