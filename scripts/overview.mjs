// Run node scripts/overview.mjs after installing the repository dependencies.
import {readFile} from 'node:fs/promises'
import {chromium} from 'playwright-core'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
const browser = await chromium.launch({executablePath:process.env.CHROMIUM || '/usr/bin/chromium'})
try {
  const page = await browser.newPage()
  const source = new URL('../docs/product/overview.html',import.meta.url)
  let html = await readFile(source,'utf8')
  for (const image of ['../../plasma-v2/figure.png','../../kv/figure.png']){
    const data = await readFile(new URL(image,source),'base64')
    html = html.replace(image,'data:image/png;base64,'+data)
  }
  await page.setContent(html)
  await page.evaluate(async()=>{
    await document.fonts.ready
    await Promise.all([...document.images].map(i=>i.decode()))
  })
  for (const width of [320,390,793]){
    await page.setViewportSize({width,height:1122})
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  }
  await page.emulateMedia({media:'print'})
  assert(await page.evaluate(()=>document.body.getBoundingClientRect().height<1122))
  await page.pdf({path:fileURLToPath(new URL('../docs/product/overview.pdf',import.meta.url)),preferCSSPageSize:true,printBackground:true})
} finally {
  await browser.close()
}
