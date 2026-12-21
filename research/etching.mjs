// WP-02. Isolated replay of the trusted plasma-v2 template, with optional local lighting.
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { copyFile, lstat, mkdir, mkdtemp, readFile, writeFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import { launchBrowser } from '../scripts/browser.mjs'
import { iso } from '../anatomy/kit/iso-kit.mjs'

const [input, ...extra] = process.argv.slice(2)
assert(!extra.length, 'Usage: node research/etching.mjs [local-lighting.png]')
const lighting = input && await readFile(input)
if (lighting) assert.equal(lighting.subarray(0,8).toString('hex'), '89504e470d0a1a0a', 'Expected PNG')
process.chdir(fileURLToPath(new URL('../', import.meta.url)))
const python = process.env.PYTHON || 'python3'
await mkdir('drafts', {recursive:true})
assert(!(await lstat('drafts')).isSymbolicLink(), 'Refusing a drafts symlink')
const out = await mkdtemp('drafts/etching-replay-')
console.log(out)
await mkdir(out+'/plasma')
await copyFile('plasma/knowledge.md', out+'/plasma/knowledge.md')
const scene = JSON.parse(await readFile('plasma-v2/scene.json','utf8'))
const purple = ['#e5dcff','#a690ea','#574297']
const hash = data => createHash('sha256').update(data).digest('hex')
const report = {node:process.version, lightingSha256:lighting ? hash(lighting) : null, files:{}}
const source = {}

for (const [name,mask] of [['A',scene.palette.mask],['A-edit',purple]]) {
  const dir = out+'/'+name
  await mkdir(dir)
  const native = {...scene, palette:{...scene.palette,mask}}
  await writeFile(dir+'/scene.json', JSON.stringify(native,null,2)+'\n')
  const log = execFileSync(process.execPath,['plasma-v2/render.mjs',dir])
  await writeFile(dir+'/check.log',log)
  execFileSync(python,['plasma-v2/verify.py',dir],{stdio:'inherit'})
  // Pad an existing 1500 × 1130 drawing to 4:3 without changing its coordinates.
  source[name] = (await readFile(dir+'/figure.svg','utf8'))
    .replace('width="1500" height="1130" viewBox="0 0 1500 1130"',
             'width="1520" height="1140" viewBox="-10 -5 1520 1140"')
    .replace('<rect width="1500" height="1130" fill="white"/>',
             '<rect x="-10" y="-5" width="1520" height="1140" fill="white"/>')
}
function onlyMaskChanged(before,after) {
  for (const [i,color] of purple.entries()) {
    assert(after.includes(color) && !before.includes(color))
    after = after.replaceAll(color,scene.palette.mask[i])
  }
  assert(before === after, 'Unexpected SVG edits outside the shared palette')
}
onlyMaskChanged(source.A,source['A-edit'])

const browser = await launchBrowser()
try {
  report.chromium = browser.version()
  const page = await browser.newPage({viewport:{width:1520,height:1140}})
  await page.route('**/*',route=>route.abort())
  const landings = scene.ions.map(([x,y])=>iso([x,y,scene.section.floor],scene.camera))
  for (const name of ['A','A-edit']) {
    if (lighting) {
      // Reuse the exact front-face outline. The added group owns its own clip.
      const face = await page.evaluate(svg=>{
        const doc = new DOMParser().parseFromString(svg,'image/svg+xml')
        return doc.querySelector('#cut path[fill="url(#section)"]').getAttribute('d')
      },source[name])
      const layer = '<g id="Lighting" inkscape:groupmode="layer" inkscape:label="Lighting" pointer-events="none">'+
        '<defs><clipPath id="front-light"><path d="'+face+'"/></clipPath></defs>'+
        '<image width="1500" height="1130" preserveAspectRatio="none" clip-path="url(#front-light)" opacity="0.22" href="data:image/png;base64,'+
        lighting.toString('base64')+'"/></g>'
      const marker = '<g id="Adsorbates"'
      const mixed = source[name].replace(marker,layer+marker)
      assert(mixed !== source[name] && mixed.replace(layer,'') === source[name])
      source[name.replace('A','D')] = mixed
    }
  }
  if (lighting) onlyMaskChanged(source.D,source['D-edit'])
  for (const [name,svg] of Object.entries(source)) {
    const path = out+'/'+name
    await writeFile(path+'.svg',svg)
    execFileSync(python,['research/visual/check.py',path+'.svg'],{stdio:'inherit'})
    await page.setContent('<style>body{margin:0}svg{display:block}</style>'+svg)
    const evidence = await page.evaluate(([points,mixed])=>{
      const root = document.querySelector('svg')
      if (root.clientWidth !== 1520 || root.clientHeight !== 1140) throw Error('Wrong viewport')
      const materials = root.querySelector('#Materials')
      for (const [i,[x,y]] of points.entries()) {
        const hit = root.querySelector('#argon-'+i+' ellipse')
        const p = new DOMPoint(x,y).matrixTransform(root.getScreenCTM())
        const front = document.elementsFromPoint(p.x,p.y).find(el=>materials.contains(el))
        if (Math.abs(hit.cx.baseVal.value-x)>.01 || Math.abs(hit.cy.baseVal.value-y)>.01 ||
            !front?.closest('#base')) throw Error('Misplaced or obscured impact '+i)
      }
      if (root.querySelectorAll('image').length !== Number(mixed)) throw Error('Image count')
      if (mixed && !root.querySelector('#Lighting image[clip-path="url(#front-light)"]'))
        throw Error('Missing lighting clip')
      return {impactCenters:points.length, texts:root.querySelectorAll('text').length}
    },[landings,name.startsWith('D')])
    const png = await page.screenshot({path:path+'.png'})
    report.files[name] = {...evidence, bytes:Buffer.byteLength(svg), svgSha256:hash(svg), pngSha256:hash(png)}
  }
  if (lighting) assert.notEqual(report.files.A.pngSha256, report.files.D.pngSha256)
  await writeFile(out+'/report.json',JSON.stringify(report,null,2)+'\n')
  console.log('Passed',out+'/report.json')
} finally {
  await browser.close()
}
