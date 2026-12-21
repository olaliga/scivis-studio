// SCV-043. Inspect the two trusted local SCV-007 builds against the frozen KV task.
// Optional lighting is clipped to the two groups of solids, never the annotations.
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { join } from 'node:path'
import { launchBrowser } from '../scripts/browser.mjs'

const [folder, asset] = process.argv.slice(2)
assert(folder, 'Usage: node research/kv.mjs drafts/kv-01 [lighting.png]')
const read = file => readFile(join(folder,file),'utf8')
const digest = value => createHash('sha256').update(value).digest('hex')
const frozen = await read('case.json')
assert.equal(JSON.parse(frozen).id,'kv-cache')
const original = JSON.parse(await read('A/scene.json'))
const edit = JSON.parse(await read('A-edit/scene.json'))
assert.deepEqual(original.shape,[1,8,3,64])
assert.equal(original.sceneId,'kv')
assert.deepEqual(edit,{...original,palette:{...original.palette,product:'7A43D6'}})
const changed = ['1-K3','1-V3','mark-13','text-14','text-35']
const source = {A:await read('A/figure.svg'),'A-edit':await read('A-edit/figure.svg')}
const oldColor = '#'+original.palette.product
const newColor = '#'+edit.palette.product
assert.notEqual(oldColor,newColor)
assert(source['A-edit'].replaceAll(newColor,oldColor) === source.A)
const lighting = asset && await readFile(asset)
if (lighting) assert.equal(lighting.subarray(0,8).toString('hex'),'89504e470d0a1a0a')
const report = {caseSha256:digest(frozen),lightingSha256:lighting ? digest(lighting) : null,
  readerReview:'Not Tested',expertReview:'Not Tested',files:{}}
const browser = await launchBrowser()
try {
  report.chromium = browser.version()
  const page = await browser.newPage({viewport:{width:1600,height:900},javaScriptEnabled:false})
  await page.route('**/*',route=>route.abort())
  for (const [name,svg] of Object.entries(source)) {
    await page.setContent('<style>body{margin:0}</style>'+svg)
    const result = await page.evaluate(color=>{
      const root=document.querySelector('svg')
      const solids=[...root.querySelectorAll('#Solids > g')]
      return {
        ids:solids.map(g=>g.id).sort(),
        clips:solids.map(g=>g.querySelector('path').getAttribute('d')),
        labels:[...root.querySelectorAll('text')].map(t=>t.textContent),
        colored:[...root.querySelectorAll('[fill]')].filter(g=>g.getAttribute('fill')===color).map(g=>g.id)
      }
    },name==='A' ? oldColor : newColor)
    const ids = [0,1].flatMap(t=>['K','V'].flatMap(k=>Array.from({length:3+t},(_,i)=>t+'-'+k+i)))
    assert.deepEqual(result.ids,ids)
    assert.deepEqual(result.colored.sort(),changed)
    for (const label of ['1 × 8 × 3 × 64','1 × 8 × 4 × 64','logits for sampling token 4.',
      'Append its K and V to the cache.','The new query attends to all four','keys and combines their values.'])
      assert(result.labels.includes(label),label)
    const base = await page.screenshot()
    report.files[name] = {svgBytes:Buffer.byteLength(svg),sha256:digest(svg),accentIds:result.colored}
    if (!lighting) continue
    const clip = result.clips.map(d=>'<path d="'+d+'"/>').join('')
    const layer = '<g id="Lighting" inkscape:groupmode="layer" inkscape:label="Lighting" pointer-events="none">'+
      '<defs><clipPath id="cache-light">'+clip+'</clipPath></defs>'+
      '<image x="90" y="340" width="880" height="230" preserveAspectRatio="none" opacity="0.15" '+
      'clip-path="url(#cache-light)" href="data:image/png;base64,'+lighting.toString('base64')+'"/></g>'
    const marker = '<g inkscape:groupmode="layer" inkscape:label="Annotations"'
    const mixed = svg.replace(marker,layer+marker)
    assert(mixed !== svg && mixed.replace(layer,'')===svg)
    await page.setContent('<style>body{margin:0}</style>'+mixed)
    assert.equal(await page.locator('#Lighting image').count(),1)
    const png = await page.screenshot()
    assert(!base.equals(png),'lighting was invisible')
    const id = name.replace('A','D')
    await mkdir(join(folder,id))
    await writeFile(join(folder,id,'figure.svg'),mixed)
    await writeFile(join(folder,id,'figure.png'),png)
    report.files[id] = {svgBytes:Buffer.byteLength(mixed),sha256:digest(mixed),unchangedOutsideLighting:true}
  }
  if (lighting) {
    const d = await read('D/figure.svg')
    assert((await read('D-edit/figure.svg')).replaceAll(newColor,oldColor)===d)
  }
  await writeFile(join(folder,'kv-check.json'),JSON.stringify(report,null,2)+'\n',{flag:'wx'})
  console.log(report)
} finally {
  await browser.close()
}
