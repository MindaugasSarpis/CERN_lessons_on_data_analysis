// Screenshots of the built sample deck at given slides and clicks, 2x.
// usage: node scripts/look-s2/shots.mjs <dist dir> <out dir> <slide[:clicks[:press text]]> …
import { chromium } from 'playwright-chromium'
import { spawn } from 'node:child_process'
import { mkdirSync } from 'node:fs'
const [dir, out, ...jobs] = process.argv.slice(2)
mkdirSync(out, { recursive: true })
const port = 4900 + Math.floor(Math.random() * 90)
const srv = spawn('python3', ['-m', 'http.server', String(port), '-d', dir, '--bind', '127.0.0.1'], { stdio: 'ignore' })
await new Promise((r) => setTimeout(r, 1200))
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] })
const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 })
for (const job of jobs) {
  const [slide, clicks = '0', press = '', wait = '2500'] = job.split(':')
  const p = await ctx.newPage()
  await p.goto(`http://127.0.0.1:${port}/#/${slide}?clicks=${clicks}`)
  await p.waitForTimeout(Number(wait))
  if (press === 'probe') {
    console.log(slide, JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('section.x3d')].filter((x) => x.getClientRects().length).map((x) => ({ state: x.dataset.state, tags: [...new Set([...x.querySelectorAll('g.x3d-items *')].map((e) => e.tagName))].join(','), n: x.querySelectorAll('g.x3d-items *').length, cls: x.querySelector('g.x3d-items')?.parentElement?.tagName })))))
  } else if (press) {
    for (const t of press.split('+')) { await p.getByText(t, { exact: true }).first().click(); await p.waitForTimeout(1600) }
  }
  await p.mouse.move(640, 5)
  const name = `${out}/slide-${String(slide).padStart(3, '0')}${clicks !== '0' || (press && press !== 'probe') ? `-${clicks}${press && press !== 'probe' ? '-' + press.replace(/[^a-z]+/gi, '_') : ''}` : ''}.png`
  await p.screenshot({ path: name })
  await p.close()
  console.log('wrote', name)
}
await b.close(); srv.kill()
