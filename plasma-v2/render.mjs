import * as k from '../anatomy/kit/iso-kit.mjs'
import * as A from '../anatomy/kit/audit.mjs'
import fs from 'node:fs'
import assert from 'node:assert/strict'
import { launchBrowser } from '../scripts/browser.mjs'
import { fileURLToPath } from 'node:url'
process.chdir(process.argv[2] ?? fileURLToPath(new URL('.',import.meta.url)))
const scene=JSON.parse(fs.readFileSync('scene.json'))
assert.equal(scene.sceneId, 'plasma-v2')
const {section:s,camera:P,palette,ions}=scene
const {width:w,depth:d,floor:f,relief:h,mask:m,opening:[a,b]}=s
assert(0<a&&a<b&&b<w&&Math.min(d,f,h,m)>0)
const q=(...p)=>k.iso(p,P), R=A.recorder(P)
const path=(D,fill,extra='')=>`<path d="${D}" fill="${fill}" ${extra}/>`
const stroke=(D,color,width,extra='')=>path(D,'none',`stroke="${color}" stroke-width="${width}" stroke-linecap="round" ${extra}`)
const circle=(x,y,r,fill,extra='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" ${extra}/>`
const text=(x,y,t,size=27,color='#17334e',anchor='start')=>`<text x="${x}" y="${y}" fill="${color}" font-size="${size}" font-weight="600" text-anchor="${anchor}">${t}</text>`
const group=(id,v)=>`<g id="${id}">${v}</g>`
const layer=(id,v)=>`<g id="${id}" inkscape:groupmode="layer" inkscape:label="${id}">${v}</g>`
const paint=id=>'url(#'+id+')'
let defs=`<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="16"/></filter>
<linearGradient id="floor"><stop stop-color="#6684a0"/><stop offset=".25" stop-color="#adc8dc"/><stop offset=".74" stop-color="#e2edf6"/><stop offset="1" stop-color="#708ba9"/></linearGradient>
<linearGradient id="beam" x2="0" y2="1"><stop stop-color="#408fff" stop-opacity="0"/><stop offset="1" stop-color="#3356da" stop-opacity=".28"/></linearGradient>
<pattern id="section" width="9" height="9" patternUnits="userSpaceOnUse"><path stroke="white" stroke-opacity=".14" d="M0 9L9 0"/></pattern>`
for(const [id,[light,mid,dark]] of Object.entries(palette)){
 defs+=`<radialGradient id="${id}" cx=".32" cy=".24" r=".78"><stop stop-color="white"/><stop offset=".23" stop-color="${light}"/><stop offset=".65" stop-color="${mid}"/><stop offset="1" stop-color="${dark}"/></radialGradient>
 <linearGradient id="${id}Top" x2=".9" y2=".7"><stop stop-color="${light}"/><stop offset=".95" stop-color="${mid}"/></linearGradient>
 <linearGradient id="${id}Side" x2=".85" y2=".25"><stop stop-color="${mid}"/><stop offset="1" stop-color="${dark}"/></linearGradient>`
}
function slab(id,mat,x,width,z,H){
 const plan={x,y:0,w:width,d,r:0}, geo=k.slabOf(plan,z,H,P)
 let v=path(geo.fill,paint(mat+'Side'))
 for(const face of geo.shades)if(face)v+=path(face,'#112944','opacity=".21"')
 v+=path(geo.top,paint(id==='base'?'floor':mat+'Top'),'stroke="#ecfbff" stroke-width="1.6"')
 R.put({piece:id,at:[x+width/2,d/2,z+H/2],svg:group(id,v),shapes:[R.solid(A.slab(plan,z,H,{name:id,ground:z===0},1))]})
}
slab('base','silicon',0,w,0,f)
for(const [id,x,W] of [['left',0,a],['right',b,w-b]]){
 slab(id,'silicon',x,W,f,h)
 slab('mask-'+id,'mask',x,W,f+h,m)
}
A.settle(R,P,{states:[0],step:1})
A.auditOrExit(R,P,{argv:['--audit'],frames:[0],apart:false})
const polygon=pts=>'M'+pts.map(p=>q(...p)).join('L')+'Z'
const shadow=path(polygon([[0,0,-17],[w,0,-17],[w,d,-17],[0,d,-17]]),'#142f52','opacity=".26" filter="url(#blur)"')
const solids=R.items.sort((a,b)=>a.key-b.key).map(o=>o.svg).join('')
const front=polygon([[0,d,0],[w,d,0],[w,d,f+h],[b,d,f+h],[b,d,f],[a,d,f],[a,d,f+h],[0,d,f+h]])
const side=polygon([[w,0,0],[w,d,0],[w,d,f+h],[w,0,f+h]])
const faces=path(side,'#395570')+path(front,paint('siliconSide'))+path(front,paint('section'),'stroke="#ebf7ff" stroke-width="1.4"')
const ball=(x,y,r,id)=>circle(x,y,r,paint(id),'stroke="'+palette[id][2]+'" stroke-width=".9"')
const plus=(x,y)=>stroke(`M${x-8} ${y}h16m-8 -8v16`,'white',3.6)
const arrow=(D,x,y,angle,col)=>stroke(D,col,3.4)+path('M0 0L-8 -21L0 -17L8 -21Z',col,`transform="translate(${x} ${y}) rotate(${angle})"`)
let flows='',gas='',sites=''
for(const [i,[X,Y,top]] of ions.entries()){
 assert(X>a&&X<b&&Y>0&&Y<d)
 const [x,y]=q(X,Y,f)
 flows+=group('argon-'+i,path(`M${x-6} ${top}H${x+6}L${x+16} ${y-25}h-32Z`,paint('beam'))+
 arrow(`M${x} ${top+30}V${y-32}`,x,y-16,0,'#4167da')+ball(x,top,22,'argon')+plus(x,top)+
 `<ellipse cx="${x}" cy="${y}" rx="17" ry="7" fill="#eefbff" stroke="#648ceb" stroke-width="2"/>`)
}
for(const [i,[x,y,r]] of [[204,297,12],[266,199,17],[292,328,10],[370,257,14],[412,128,10],[483,302,12],[578,60,11],[641,327,16],[716,252,11],[777,365,15],[874,230,17],[954,255,9],[945,489,11],[994,130,10],[322,100,9],[504,415,10],[698,461,12]].entries()){
 gas+=group('neutral-'+i,ball(x,y,r,'chlorine'))
}
gas+=arrow('M380 282Q448 378 479 505',483,521,-14,'#d87622')+arrow('M864 256Q815 334 759 404',749,418,37,'#d87622')
for(const [i,[X,Y]] of [[215,303],[246,290],[275,279],[303,297],[333,280],[357,295],[404,270],[391,240],[401,214],[373,202],[386,265],[422,290],[387,306],[239,254],[261,224],[292,239],[332,226],[344,185],[302,142],[268,92],[249,135],[227,161]].entries()){
 const [x,y]=q(X,Y,f)
 sites+=group('site-'+i,stroke(`M${x} ${y}v-12`,'#495b72',4)+ball(x,y-13,7,'chlorine'))
}
const product=group('exit',arrow('M738 718C865 641 865 451 922 413',936,403,-123,'#7551af')+ball(960,386,17,'product'))
const lead=(D,x,y)=>stroke(D,'#fff',5)+stroke(D,'#465c74',1.9)+circle(x,y,5,'#334b63','stroke="white" stroke-width="2"')
let labels=text(56,108,'Cl radicals')+lead('M59 128H192L249 183',249,183)+
 text(38,556,'Mask')+lead('M60 573H164L259 521',259,521)+
 text(56,867,'Silicon')+lead('M60 883H206L316 797',316,797)+
 text(905,64,'Ar⁺ ions')+lead('M904 79H856L837 84',837,84)+
 text(1265,791,'Etched trench')+lead('M1266 808H1100L628 790',628,790)+
 text(1035,340,'Ejected product',23,'#6442a0','end')+lead('M959 350V362',959,362)
const lens=path('M715 710L1029 265L1095 406L775 730Z','#c5dfee','opacity=".13"')+
 stroke('M775 730L1095 406','#52728e',1.8,'stroke-dasharray="6 7"')+
 `<ellipse cx="723" cy="744" rx="53" ry="32" fill="none" stroke="white" stroke-width="6"/><ellipse cx="723" cy="744" rx="53" ry="32" fill="none" stroke="#345979" stroke-width="2"/>`
let micro=circle(1240,252,211,'white','stroke="#476883" stroke-width="2"')+circle(1240,252,202,'#eff6fb')
defs+='<clipPath id="window">'+circle(1240,252,202,'white')+'</clipPath>'
let close=path('M1020 326H1450V470H1020Z','#bed2e3')
for(let j=0;j<3;j++)for(let i=0;i<8;i++){
 const x=1045+i*58+(j%2)*29,y=326+j*51
 close+=ball(x,y,25,'silicon')
 if(!j&&i<4) close+=stroke(`M${x} 304v-32`,'#435c77',7)+ball(x,260,17,'chlorine')
}
close+=arrow('M1264 157V277',1264,293,0,'#4167da')+ball(1264,125,23,'argon')+plus(1264,125)+
 arrow('M1300 294Q1355 270 1363 212',1365,196,-172,'#7551af')+ball(1368,165,19,'product')+
 text(1085,217,'Si–Cl',24)+text(1248,385,'Si',20,'#142841','middle')
micro+='<g clip-path="url(#window)">'+close+'</g>'+text(1240,500,'Surface reaction',26,'#17334e','middle')
const base=layer('Shadow',shadow)+layer('Materials',solids+group('cut',faces))+layer('Adsorbates',sites)+layer('Flux',flows+gas+product)
const overlay=layer('Detail',lens+micro)+layer('Labels',labels+text(1435,1088,'Conceptual · Not to scale',21,'#526a81','end'))
function svg(content,art=false){
 const dimensions=art?'width="1250" height="1100" viewBox="60 0 1250 1100"':'width="1500" height="1130" viewBox="0 0 1500 1130"'
 return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" ${dimensions} font-family="Arial,sans-serif"><defs>${defs}</defs>${content}</svg>`}
const browser=await launchBrowser()
const page=await browser.newPage({viewport:{width:1500,height:1130},deviceScaleFactor:2})
for(const [name,body] of [['figure','<rect width="1500" height="1130" fill="white"/>'+base+overlay],['art',base]]){
 const v=svg(body,name==='art')
 fs.writeFileSync(name+'.svg',v)
 await page.setContent('<style>body{margin:0}</style>'+v)
 await page.locator('svg').screenshot({path:name+'.png',omitBackground:true})
}
const html=`<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Plasma etching · SciVis</title>
<style>body{font:17px/1.55 system-ui;color:#17334e;margin:auto;max-width:1100px}svg{display:block;width:100%;height:auto}button{font:inherit;padding:.4em 1em;background:white;border:1px solid #52728e;border-radius:2em;color:inherit}footer{margin:1rem}body.plain #Labels,body.plain #Detail{display:none}</style>
${svg(base+overlay)}<footer><button onclick="this.textContent=document.body.classList.toggle('plain')?'顯示標註':'隱藏標註'">隱藏標註</button>
<p>藍色 Ar⁺ 離子沿近法線方向轟擊矽表面。橙色的中性氯自由基可吸附在裸露的矽上，形成 Si–Cl 鍵。離子撞擊有助於移除表面反應產物（紫色）。</p>
<p>原理示意，未依比例繪製。粒子數量與軌跡不代表實際通量或模擬結果。</p></footer></html>`
fs.writeFileSync('preview.html',html)
await page.setViewportSize({width:390,height:844})
await page.setContent(html)
assert(await page.evaluate(()=>document.documentElement.scrollWidth===390))
await page.locator('button').click()
assert(await page.locator('#Detail').isHidden())
await page.locator('button').click()
assert(await page.locator('#Detail').isVisible())
console.log('Chromium 390px layout and annotation toggle passed')
await browser.close()
