// Give the upstream audit one standalone HTML file on an OS-assigned loopback port.
import { execFile } from 'node:child_process'
import { once } from 'node:events'
import { readFile } from 'node:fs/promises'
import { createServer } from 'node:http'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { promisify } from 'node:util'
import { browserPath } from './browser.mjs'

const [directory, file, flag] = process.argv.slice(2)
if (!file || (flag && flag !== '--require-lines')) {
  throw new Error('Usage: bash lines.sh <directory> <file.html> [--require-lines]')
}
const html = await readFile(join(directory, file))
const path = '/' + encodeURIComponent(file)
let served = false
const server = createServer((request, response) => {
  if (request.url !== path) return response.writeHead(404).end()
  served = true
  response.writeHead(200, {'Content-Type':'text/html; charset=utf-8'}).end(html)
})
server.listen(0, '127.0.0.1')
try {
  await once(server, 'listening')
  const url = 'http://127.0.0.1:' + server.address().port + path
  const audit = fileURLToPath(new URL('../anatomy/scripts/lines.mjs', import.meta.url))
  const {stdout, stderr} = await promisify(execFile)(process.execPath, [audit, url], {
    env: {...process.env, CHROME_PATH: browserPath()}
  })
  process.stdout.write(stdout)
  process.stderr.write(stderr)
  if (!served || !/^console: clean$/m.test(stdout) ||
      (flag && !/^line ends: 0 of [1-9]\d* ends on [1-9]\d* lines float$/m.test(stdout))) {
    throw new Error('Incomplete Anatomy audit. Check Chromium and loopback access. See INSTALL.md.')
  }
} finally {
  server.close()
}
