import * as k from './anatomy/kit/iso-kit.mjs'
import * as A from './anatomy/kit/audit.mjs'
import fs from 'node:fs'
import pptxgen from 'pptxgenjs'
import {chromium} from 'playwright-core'
import assert from 'node:assert/strict'
const dir=process.argv[2], read=f=>fs.readFileSync(dir+'/'+f,'utf8'), save=(f,v)=>fs.writeFileSync(dir+'/'+f,v)
const s=JSON.parse(read('scene.json')), c=s.palette
const ppt=new pptxgen()
ppt.layout='LAYOUT_WIDE'
const slide=ppt.addSlide(), ink='142B47', soft='425B73'
const P=s.camera??{origin:[310,423],scale:1.15,azimuth:55,elevation:30}
const R=A.recorder(P), project=(...a)=>k.iso(a,P)
for(const [id,mat,x,y,z,w,d,h] of s.objects){
 assert(w>0&&d>0&&h>0&&c[mat])
 const plan={x,y,w,d,r:0}, paths=k.slabOf(plan,z,h,P)
 const svg='<g id="'+id+'" fill="#'+c[mat]+'"><path d="'+paths.fill+'"/>'+
 paths.shades.map((path,i)=>path?'<path fill="#061A38" opacity="'+[.12,.22,.32,.42][i]+'" d="'+path+'"/>':'').join('')+
 '<path fill="none" stroke="#fff" stroke-width="1.4" d="'+paths.top+'"/></g>'
 R.put({piece:id,at:[x+w/2,y+d/2,z+h/2],svg,shapes:[R.solid(A.slab(plan,z,h,{name:id,ground:z===0},1))]})
}
A.settle(R,P,{states:[0],step:1})
A.auditOrExit(R,P,{argv:['--audit'],frames:[0],apart:false})
const body=R.items.sort((a,b)=>a.key-b.key).map(o=>o.svg).join('')
const wrap=v=>'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="1600" height="900" viewBox="0 0 1600 900">'+v+'</svg>'
const browser=await chromium.launch({executablePath:'/usr/bin/chromium'})
const page=await browser.newPage({viewport:{width:1600,height:900},deviceScaleFactor:2})
await page.setContent('<style>body{margin:0}</style>'+wrap(body))
slide.addImage({data:'data:image/png;base64,'+(await page.screenshot({omitBackground:true})).toString('base64'),x:0,y:0,w:1600/120,h:7.5,objectName:'Anatomy solids'})
let art='',i=0
function label(x,y,t,n=25,color=ink,b=true){
 const id='text-'+(++i)
 art+='<text id="'+id+'" x="'+x+'" y="'+y+'" font-family="Arial,sans-serif" font-size="'+n+'" font-weight="'+(b?700:400)+'" fill="#'+color+'">'+t.replaceAll('&','&amp;').replaceAll('<','&lt;')+'</text>'
 slide.addText(t,{objectName:id,x:x/120,y:(y-n)/120,w:(1600-x)/120,h:n*1.25/120,fontFace:'Arial',fontSize:n*.6,bold:b,color,margin:0,wrap:false})
}
function dot(x,y,r,color){
 const id='mark-'+(++i)
 art+='<circle id="'+id+'" cx="'+x+'" cy="'+y+'" r="'+r+'" fill="#'+color+'"/>'
 slide.addShape('ellipse',{objectName:id,x:(x-r)/120,y:(y-r)/120,w:r/60,h:r/60,fill:{color},line:{transparency:100}})
}
function line(x,y,X,Y,color,w=4,arrow=true){
 const id='flow-'+(++i), a=Math.atan2(Y-y,X-x),len=Math.hypot(X-x,Y-y)
 art+='<g id="'+id+'" transform="translate('+x+' '+y+') rotate('+a*180/Math.PI+')" fill="#'+color+'"><rect y="'+(-w/2)+'" width="'+(len-(arrow?14:0))+'" height="'+w+'"/>'+(arrow?'<path d="M'+len+' 0l-18 -9v18Z"/>':'')+'</g>'
 slide.addShape('line',{objectName:id,x:Math.min(x,X)/120,y:Math.min(y,Y)/120,w:Math.abs(X-x)/120,h:Math.abs(Y-y)/120,flipH:X<x,flipV:Y<y,line:{color,width:w*.6,endArrowType:arrow?'triangle':undefined}})
}
label(70,60,s.tag,21,c.ion)
label(68,132,s.title,54)
line(70,171,1530,171,'D9E2EB',2,false)
line(975,210,975,766,'D9E2EB',2,false)
s.notes.forEach(([key,title,...lines],j)=>{
 const y=245+j*144
 dot(1030,y-10,10,c[key])
 label(1057,y,title,31,c[key])
 lines.forEach((t,l)=>label(1057,y+43+l*33,t,26,soft,false))
})
if(dir==='plasma'){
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
}else (await import('./cache.mjs')).draw({s,c,label,dot,line,project})
label(1210,833,'Conceptual  /  Not to scale',23,soft,false)
const layer=(id,v)=>'<g inkscape:groupmode="layer" inkscape:label="'+id+'" id="'+id+'">'+v+'</g>'
const svg=wrap('<rect width="1600" height="900" fill="white"/>'+layer('Solids',body)+layer('Annotations',art))
save('figure.svg',svg)
const html='<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1"><meta charset="utf-8"><title>SciVis</title><style>body{margin:0;font:18px/1.45 sans-serif;color:#142b47}svg{width:100%;height:auto;display:block}section{margin:1em}@media(min-width:800px){section{display:none}}</style><main class="iso-plate">'+svg+'</main><section>'+s.notes.map(([,t,a,b])=>'<p><strong>'+t+'</strong><br>'+a+' '+b+'</p>').join('')+'</section>'
save('preview.html',html)
await page.setContent(html)
await page.locator('svg').screenshot({path:dir+'/figure.png'})
await page.setViewportSize({width:390,height:844})
assert(await page.evaluate(()=>document.documentElement.scrollWidth===390&&document.querySelector('svg').clientWidth===390))
await browser.close()
await ppt.writeFile({fileName:dir+'/figure.pptx'})
console.log(dir,'390px OK')
