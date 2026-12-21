// Used before npm ci as well as by the renderers. Keep discovery dependency-free.
import { accessSync, constants, statSync } from 'node:fs'
import { delimiter, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

export function browserPath(env = process.env) {
  const override = env.CHROMIUM || env.CHROME_PATH
  const names = ['chromium', 'chromium-browser', 'google-chrome', 'google-chrome-stable']
  const paths = override ? [override] : [
    ...(env.PATH || '').split(delimiter).filter(Boolean).flatMap(dir => names.map(name => join(dir, name))),
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
  ]
  for (const path of paths) {
    try {
      accessSync(path, constants.X_OK)
      if (statSync(path).isFile()) return resolve(path)
    } catch { /* Try the next executable on PATH. */ }
  }
  throw new Error('Cannot run ' + (override || 'Chromium / Chrome') +
    '. Install a browser or set CHROMIUM to its executable path. See INSTALL.md.')
}

export async function launchBrowser() {
  const { chromium } = await import('playwright-core')
  return chromium.launch({executablePath: browserPath()})
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  try {
    console.log(browserPath())
  } catch (error) {
    console.error(error.message)
    process.exitCode = 1
  }
}
