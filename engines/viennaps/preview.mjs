// Rasterize only trusted, locally generated figure.svg content for the optional preview.
import { readFile, writeFile } from 'node:fs/promises'
import { join } from 'node:path'
import { launchBrowser } from '../../scripts/browser.mjs'

const folder = process.argv[2]
const svg = await readFile(join(folder, 'figure.svg'), 'utf8')
const browser = await launchBrowser()
try {
  const page = await browser.newPage({viewport:{width:1320,height:900},deviceScaleFactor:2,javaScriptEnabled:false})
  await page.route('**/*', route=>route.abort())
  await page.setContent('<style>body{margin:0}svg{display:block}</style>'+svg.slice(svg.indexOf('<svg')))
  const image = await page.screenshot()
  await writeFile(join(folder,'figure.png'),image,{flag:'wx'})
} finally {
  await browser.close()
}
