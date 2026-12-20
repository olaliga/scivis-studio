import assert from 'node:assert/strict'
import fs from 'node:fs/promises'
import { chromium } from 'playwright-core'

const root = new URL('../', import.meta.url)
const preview = process.argv.includes('--preview')
const browser = await chromium.launch({executablePath:'/usr/bin/chromium'})
try {
  const page = await browser.newPage({viewport:{width:390,height:850},hasTouch:preview,isMobile:preview,acceptDownloads:true})
  const errors = []
  page.on('pageerror',error=>errors.push(String(error)))
  if(preview){
    await page.goto('http://127.0.0.1:3000/')
    for(const hidden of ['/drafts/', '/.git/config', '/download/plasma-v2/figure.pptx']){
      assert.equal((await page.request.get('http://127.0.0.1:3000'+hidden)).status(),404)
    }
    const [zip] = await Promise.all([page.waitForEvent('download'),page.locator('header a').tap()])
    assert.equal(zip.suggestedFilename(),'SciVis-Studio.zip')
    assert.equal(await zip.failure(),null)
    if(process.env.SHOTS) await zip.saveAs(process.env.SHOTS+'/download.zip')
  } else {
    await page.route('**/*', route => {errors.push(route.request().url().slice(0,60));return route.abort()})
    await page.setContent(await fs.readFile(new URL('drafts/scivis-gallery.html',root),'utf8'))
  }
  for (const width of preview ? [390,320,430] : [390,1280]) {
    await page.setViewportSize({width,height:850})
    for (const [topic, views] of [
      ['電漿蝕刻',['plasma-v2/figure','plasma-v2/art','plasma/figure']],
      ['LLM KV Cache',['kv/figure','executive/figure']],
      ['CNN 卷積',[]],['表面吸附',[]]
    ]) {
      await page.locator('nav button').filter({hasText:topic}).click()
      assert.equal(await page.locator('h1').innerText(),topic)
      assert.equal(await page.locator('#views button').count(),views.length)
      assert.equal(await page.locator('#draft').isVisible(),!views.length)
      if (!views.length) assert.equal(await page.locator('#formats a[download]').count(),0)
      assert((await page.locator('#brief').inputValue()).length>80)
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
      for(const [i,stem] of views.entries()){
        await page.locator('#views button').nth(i).click()
        await page.locator('img').evaluate(img=>img.decode())
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
        const files=await page.locator('#formats a[download]').evaluateAll(anchors=>anchors.map(a=>[a.download,a.href]))
        assert.equal(files.length,stem.startsWith('plasma-v2') ? 2 : 3)
        for(const [name,href] of files){
          const ext=name.split('.').pop()
          assert.equal(name,stem.replace('/','-')+'.'+ext)
          const original = await fs.readFile(new URL(stem+'.'+ext,root))
          if(preview){
            const [file] = await Promise.all([page.waitForEvent('download'),page.locator('#formats a[download="'+name+'"]').tap()])
            assert.equal(file.suggestedFilename(),name)
            assert.deepEqual(await fs.readFile(await file.path()),original)
          } else {
            assert.deepEqual(Buffer.from(href.split(',')[1],'base64'),original)
          }
        }
      }
    }
    await page.locator('#copy').click()
    await page.waitForFunction(()=>document.getElementById('status').textContent!=='')
    if(process.env.SHOTS){
      await page.locator('nav button').first().click()
      await page.locator('img').evaluate(img=>img.decode())
      await page.screenshot({path:process.env.SHOTS+'/gallery-'+width+'.png',fullPage:true})
    }
    console.log('Gallery views, draft states and files passed at '+width+'px')
  }
  assert.deepEqual(errors,[])
} finally {
  await browser.close()
}
