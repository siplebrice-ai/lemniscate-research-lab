function negativeAudit(){
 const C={};const ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const z=Q(0),one=Q(1),add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),scale=(a,b)=>mul(a,Q(b)),div=(a,b)=>mul(a,Q(1,b)),neg=a=>scale(a,-1),sub=(a,b)=>add(a,neg(b)),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const g=(sg,j,k)=>Q(sg===-1&&(j+k)%2?-1:1,fact(j)*fact(k));
 const pole=(j,k)=>j!==0?3:k!==0?2:1;
 const range=(a,b)=>Array.from({length:Math.max(0,b-a+1)},(_,i)=>a+i);
 const memo=f=>{const M=new Map();return (...a)=>{let k=a.join(",");if(!M.has(k))M.set(k,f(...a));return M.get(k)}};
 const section=(j,k,h)=>j>=0&&k>=0&&h===-1-2*j-k?g(-1,j,k):z;
 const kernel=(j,k,h)=>j>=0&&k>=0&&h===-2*j-k?g(-1,j,k):z;
 function L(x,j,k,h){
  return [scale(x(j,k,h+1),h+1),scale(x(j,k,h+2),k-j),scale(x(j,k,h+3),j),x(j,k-1,h+3),neg(x(j,k-1,h+2)),x(j-1,k,h+5),neg(x(j-1,k,h+4)),scale(x(j-1,k,h+3),-2)].reduce(add,z);
 }
 function solve(f,B,bound,outer,J,K,H){
  if(J<0||K<0||H<0)throw Error("expand target to contain origin");
  const j0=Math.min(0,outer),lo=memo(j=>Math.min(0,...range(outer,j).map(B)));
  const present=(j,k)=>j>=outer&&k>=B(j);
  const pmin=(j,k)=>j>0?3:k>0?2:1;
  const U=(j,k)=>H+2*(J-j)+(K-k)-pmin(j,k);
  const data=new Map();
  for(let j of range(outer,J))for(let k of range(B(j),K))for(let h of range(bound(j,k),U(j,k)))data.set([j,k,h].join(","),f(j,k,h));
  function F(j,k,h){
   if(!present(j,k)||h<bound(j,k))return z;
   if(j>J||k>K||h>U(j,k))throw Error("uncertified forcing "+[j,k,h,U(j,k)]);
   const v=data.get([j,k,h].join(","));if(!v)throw Error("missing materialized forcing");return v;
  }
  function sum(j,k,fun){
   let a=z;for(let i of range(j0,j))for(let l of range(lo(i),k))a=add(a,fun(i,l));return a;
  }
  const gb=memo((j,k)=>{let m=Infinity;for(let i of range(outer,j))for(let l of range(B(i),k))m=Math.min(m,bound(i,l)-2*(j-i)-(k-l));return m});
  const gf=memo((j,k,h)=>sum(j,k,(i,l)=>mul(g(1,j-i,k-l),F(i,l,h+2*(j-i)+k-l))));
  const y=memo((j,k,h)=>{
   if(h<gb(j,k)+pole(j,k))return z;
   if(j)return div(sub(sub(gf(j,k,h-3),scale(y(j,k,h-1),k-j)),scale(y(j,k,h-2),h-2)),j);
   if(k)return div(sub(gf(j,k,h-2),scale(y(j,k,h-1),h-1)),k);
   return h?div(gf(j,k,h-1),h):z;
  });
  const X=memo((j,k,h)=>{
   if(j<j0||k<lo(j))return z;
   if(j>J||k>K||h>H)throw Error("target overflow");
   return sum(j,k,(i,l)=>mul(g(-1,j-i,k-l),y(i,l,h+2*(j-i)+k-l)));
  });
  const xb=memo((j,k)=>{let m=Infinity;for(let i of range(j0,j))for(let l of range(lo(i),k))m=Math.min(m,gb(i,l)+pole(i,l)-2*(j-i)-(k-l));return m});
  return {X,c:gf(0,0,-1),lo,xb,j0};
 }
 function check(f,B,bound,outer,name,truth=null,expected=null){
  const J=2,K=2,T=2,A=solve(f,B,bound,outer,J,K,T+5),P=solve(f,B,bound,outer,J+1,K+1,T+7);
  ck("obstruction nesting",eq(A.c,P.c)); if(expected)ck("specified obstruction",eq(A.c,expected));
  for(let j of range(A.j0,J))for(let k of range(A.lo(j),K)){
   // Conservative lower endpoint for all forward terms and target forcing.
   let b=Math.min(bound(j,k),-1-2*j-k,A.xb(j,k)-3,A.xb(j,k-1)-3,A.xb(j-1,k)-5,T);
   for(let h of range(b,T)){
    ck("projected residual",eq(L(A.X,j,k,h),sub(f(j,k,h),mul(A.c,section(j,k,h)))));
    ck("homogeneous residual",eq(L(kernel,j,k,h),z));
    ck("nested solution",eq(A.X(j,k,h),P.X(j,k,h)));
    if(truth)ck("manufactured solution",eq(A.X(j,k,h),truth(j,k,h)));
   }
  }
  return {name,obstruction:A.c.map(String).join("/")};
 }
 const details=[];
 for(let n=0;n<5;n++){
  const B=j=>-j*j-2,b=(j,k)=>-j*j-k*k-3-n%2,outer=-2;
  const f=(j,k,h)=>j<outer||k<B(j)||h<b(j,k)?z:Q(((n+3)*(j+5)+(k+12))%7-3,1n<<BigInt(h-b(j,k)+1));
  details.push(check(f,B,b,outer,"infinite "+n));
 }
 const f=(j,k,h)=>j===-1&&k===-1&&h===2?one:z;
 details.push(check(f,j=>-1,(j,k)=>-8,-1,"negative mode feeds residue",null,one));
 const P=(j,k,h)=>j===-1&&k===-1&&h===3?one:z;
 details.push(check((j,k,h)=>L(P,j,k,h),j=>-1,(j,k)=>-8,-1,"manufactured negative gauge constant",(j,k,h)=>sub(P(j,k,h),kernel(j,k,h)),z));
 ck("section normalization",eq(section(0,0,-1),one));
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0),details};
}
console.log(negativeAudit());