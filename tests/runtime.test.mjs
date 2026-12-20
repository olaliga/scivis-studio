// Run with node --test tests/runtime.test.mjs. No downloads or rendering required.
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { test } from 'node:test'
import { browserPath } from '../scripts/browser.mjs'

test('browser selection honours overrides and rejects broken paths', () => {
  // Use the Node executable as a stand-in for path resolution only.
  assert.equal(browserPath({CHROMIUM: process.execPath, CHROME_PATH:'/missing'}), process.execPath)
  assert.equal(browserPath({CHROME_PATH:process.execPath}), process.execPath)
  assert.throws(() => browserPath({CHROMIUM:'/no/such/chrome', PATH:process.env.PATH}), /CHROMIUM/)
})

test('doctor fails early with an actionable error for a missing browser', () => {
  const result = spawnSync('bash', ['scripts/doctor.sh'], {
    env:{...process.env, CHROMIUM:'/no/such/chrome'}, encoding:'utf8'
  })
  assert.ifError(result.error)
  assert.equal(result.status, 1)
  assert.match(result.stderr, /CHROMIUM/)
})

test('render accepts only named examples and explicit in-place requests', () => {
  for (const args of [['../kv'], ['unknown'], ['kv','--inplace'], ['kv','--in-place','extra']]) {
    const result = spawnSync('bash', ['scripts/render.sh', ...args], {encoding:'utf8'})
    assert.ifError(result.error)
    assert.equal(result.status, 2)
    assert.match(result.stderr, /Usage/)
  }
})
