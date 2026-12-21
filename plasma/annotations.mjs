export function draw({c, label, dot, line, project}) {
 for(const [j,[x,y]] of [[190,212],[218,177],[242,140],[270,118],[279,78]].entries()){
  const [u,v]=project(x,y,68), top=235+(j%2)*44
  dot(u,top,17,c.ion)
  label(u-9,top+9,'+',29,'FFFFFF')
  line(u,top+24,u,v-10,c.ion)
 }
 for(const [x,y] of [[219,222],[239,196],[272,165],[265,132],[199,159],[238,112],[261,78]]){
  const [u,v]=project(x,y,68)
  dot(u,v-4,7,c.neutral)
 }
 for(const [x,y] of [[186,250],[266,230],[301,303],[365,199],[448,210],[623,226],[685,278],[733,238],[780,325],[690,385],[260,332],[730,356]]){
  dot(x,y,10,c.neutral)
 }
 line(301,315,348,376,c.neutral)
 line(675,304,604,392,c.neutral)
 const [u,v]=project(265,209,68)
 line(u,v-8,u,428,c.product)
 dot(u,404,15,c.product)
 dot(u+15,395,8,c.product)
 dot(u-11,391,8,c.product)
 ;[['mask','Mask'],['silicon','Silicon substrate'],['ion','Ar⁺ ion'],['neutral','Cl radical'],['product','Ejected product']].forEach(([m,t],j)=>{
 const x=[81,241,532,682,875][j];dot(x,825,11,c[m]);label(x+24,834,t,24)})
}
