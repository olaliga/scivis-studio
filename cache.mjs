import assert from 'node:assert/strict'
export function draw({s,c,label,line}){
 const [B,H,T,D]=s.shape
 assert([B,H,T,D].every(v=>Number.isInteger(v)&&v>0)&&T===3)
 const exec=s.audience==='executive'
 for(const [j,x] of [105,565].entries()){
  label(x,275,j?'Decode':'Prefill',35)
  label(x,318,j?'Process token 4':'Process tokens 1–3',24)
  label(x-33,423,'K',26,c.ion)
  label(x-66,478,'V',26,c.neutral)
  label(x,610,exec?(j?'Reuse 3 and add 1':'Store 3 token pairs'):[B,H,T+j,D].join(' × '),29)
  for(const key of ['K','V']){
   const row=s.objects.filter(o=>o[0].startsWith(j+'-'+key))
   assert.equal(row.length,T+j)
   row.forEach(([id,mat],i)=>{assert.equal(id,j+'-'+key+i);assert.equal(mat,i===T?'product':key==='K'?'ion':'neutral')})
  }
 }
 line(422,448,483,448,c.mask,5)
 label(90,705,exec?'Each pair stores a key and a value for one token.':'Each tensor   /   batch × heads × tokens × head dimension',25)
 label(90,834,'Keys',26,c.ion)
 label(213,834,'Values',26,c.neutral)
 label(360,834,'New key and value',26,c.product)
}
