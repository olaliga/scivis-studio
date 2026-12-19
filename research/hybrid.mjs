// A reversible raster-layer experiment on the trusted, local plasma-v2 export.
// No model calls. Rasterize only the shadow, then check the actual composition.
import { chromium } from 'playwright-core'
import { readFile, writeFile, mkdir } from 'node:fs/promises'
import { strict as assert } from 'node:assert'
import { iso } from '../anatomy/kit/iso-kit.mjs'

const source = new URL('../plasma-v2/', import.meta.url)
const out = new URL('../drafts/hybrid-probe/', import.meta.url)
const svg = await readFile(new URL('figure.svg', source), 'utf8')
const scene = JSON.parse(await readFile(new URL('scene.json', source), 'utf8'))
const {section, camera, ions} = scene
assert(ions.length > 0)
const landings = ions.map(([x,y]) => iso([x,y,section.floor],camera))

const browser = await chromium.launch({executablePath:'/usr/bin/chromium'})
try {
  const page = await browser.newPage({viewport:{width:1500,height:1130}})
  await page.route('**/*', route => route.abort())
  await page.setContent('<style>body{margin:0}svg{display:block}</style>'+svg)
  await page.evaluate(points => {
    const root = document.querySelector('svg')
    const materials = root.querySelector('#Materials')
    for(const [i,[x,y]] of points.entries()){
      const impact = root.querySelector('#argon-'+i+' ellipse')
      if (!impact || Math.abs(impact.cx.baseVal.value-x) > .01 || Math.abs(impact.cy.baseVal.value-y) > .01)
        throw Error('Unexpected impact '+i)
      const front = document.elementsFromPoint(x,y).find(el => materials.contains(el))
      if (!front?.closest('#base')) throw Error('Impact '+i+' does not land on visible silicon floor')
    }
    for(const child of root.children) {
      if (child.localName !== 'defs' && child.id !== 'Shadow') child.style.display = 'none'
    }
  }, landings)
  const shadow = await page.screenshot({omitBackground:true})
  const image = 'data:image/png;base64,' + shadow.toString('base64')
  const hybrid = svg.replace(/(<g id="Shadow"[^>]*>)(.*?)<\/g>/s,
    (_, start) => start + '<image width="1500" height="1130" href="'+image+'"/></g>')
  assert.notEqual(hybrid, svg)
  const report = await page.evaluate(async ([original,composite])=>{
    const parse = text => new DOMParser().parseFromString(text, 'image/svg+xml')
    const a = parse(original), b = parse(composite)
    if(b.querySelectorAll('image').length !== 1 || !b.querySelector('#Shadow image'))
      throw Error('Expected one raster image in Shadow')
    a.getElementById('Shadow').remove()
    b.getElementById('Shadow').remove()
    if (!a.documentElement.isEqualNode(b.documentElement)) throw Error('Non-shadow layers changed')

    const pixels = async text => {
      const url = URL.createObjectURL(new Blob([text],{type:'image/svg+xml'}))
      try {
        const img = new Image()
        img.src = url
        await img.decode()
        const canvas = document.createElement('canvas')
        canvas.width = img.width
        canvas.height = img.height
        const ctx = canvas.getContext('2d')
        ctx.drawImage(img,0,0)
        return ctx.getImageData(0,0,img.width,img.height).data
      } finally { URL.revokeObjectURL(url) }
    }
    const originalPixels = await pixels(original)
    const mixedPixels = await pixels(composite)
    const withoutShadow = await pixels(new XMLSerializer().serializeToString(a))
    let diff = 0, signal = 0
    for(let i=0;i<originalPixels.length;i++){
      diff += Math.abs(originalPixels[i]-mixedPixels[i])
      signal += Math.abs(originalPixels[i]-withoutShadow[i])
    }
    if(!signal || diff >= signal) throw Error('Raster replacement does not improve on dropping the shadow')
    return {unchangedOutsideShadow:true, textElements:b.querySelectorAll('text').length,
            rgbaAbsoluteError:diff, errorWithoutShadow:signal}
  },[svg,hybrid])
  Object.assign(report,{source:'plasma-v2/figure.svg', raster:'Shadow only, Chromium screenshot',
    viewport:[1500,1130], visibleImpactCenters:landings.length, chromium:browser.version(),
    vectorBytes:Buffer.byteLength(svg), hybridBytes:Buffer.byteLength(hybrid)})
  await mkdir(out,{recursive:true})
  await writeFile(new URL('hybrid.svg',out),hybrid)
  await writeFile(new URL('report.json',out),JSON.stringify(report,null,2)+'\n')
  console.log(report)
} finally {
  await browser.close()
}
