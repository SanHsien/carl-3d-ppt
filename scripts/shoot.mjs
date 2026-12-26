#!/usr/bin/env node
// carl-3d-ppt shoot: render every slide × beat headless on the GPU, audit layout, write a contact sheet.
// usage: node shoot.mjs <deck.html> [outDir] [--gpu auto|d3d11|metal|swiftshader]   → outDir/NN-b.jpg, contact.jpg, shots.json; exit 1 on layout errors
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const rawArgs = process.argv.slice(2);
const pos = [];
let gpuMode = process.env.CARL_3D_PPT_GPU || 'auto';
for (let i = 0; i < rawArgs.length; i++) {
  if (rawArgs[i] === '--gpu') gpuMode = rawArgs[++i] || 'auto';
  else pos.push(rawArgs[i]);
}
const [deck, outArg] = pos;
if (!deck) { console.error('usage: node shoot.mjs <deck.html> [outDir] [--gpu auto|d3d11|metal|swiftshader]'); process.exit(2); }
const outDir = path.resolve(outArg || path.join(path.dirname(deck), 'shots'));
fs.mkdirSync(outDir, { recursive: true });
let chromium;
const homeDir = os.homedir();
const searchDirs = [
  process.env.CARL_3D_PPT_PLAYWRIGHT_DIR,
  process.cwd(),
  ...(process.env.NODE_PATH ? process.env.NODE_PATH.split(path.delimiter) : []),
  ...(process.env.APPDATA ? [
    path.join(process.env.APPDATA, 'npm', 'node_modules'),
    path.join(process.env.APPDATA, 'npm', 'node_modules', '@playwright', 'mcp'),
  ] : []),
  path.join(homeDir, '.claude', 'skills', 'gstack'),
  path.join(homeDir, '.agents', 'skills', 'gstack'),
].filter(Boolean);
for (const dir of searchDirs) {
  for (const modName of ['playwright', 'playwright-core']) {
    try { ({ chromium } = createRequire(path.join(dir, 'package.json'))(modName)); break; } catch {}
  }
  if (chromium) break;
}
if (!chromium) { console.error('找不到 playwright：請設 CARL_3D_PPT_PLAYWRIGHT_DIR，或在當前目錄 npm i playwright，或使用全域 @playwright/mcp / ~/.agents/skills/gstack'); process.exit(2); }

// macOS -> metal; Windows -> d3d11 (with swiftshader fallback in auto mode); Linux -> swiftshader
function gpuCandidates(mode) {
  if (mode === 'metal') return [['--use-angle=metal']];
  if (mode === 'd3d11') return [['--use-angle=d3d11']];
  if (mode === 'swiftshader') return [['--use-angle=swiftshader', '--enable-unsafe-swiftshader']];
  if (process.platform === 'darwin') return [['--use-angle=metal']];
  if (process.platform === 'win32') return [['--use-angle=d3d11'], ['--use-angle=swiftshader', '--enable-unsafe-swiftshader']];
  return [['--use-angle=swiftshader', '--enable-unsafe-swiftshader']];
}
let browser, activeGpu = '';
for (const gpu of gpuCandidates(gpuMode)) {
  const launchOpts = { args: [...gpu, '--ignore-gpu-blocklist', '--enable-gpu'] };
  try {
    try { browser = await chromium.launch(launchOpts); }
    catch { browser = await chromium.launch({ ...launchOpts, channel: 'chrome' }); }
    activeGpu = gpu[0].replace('--use-angle=', '');
    break;
  } catch (e) {
    if (gpuMode !== 'auto') throw e;
  }
}
if (!browser) { console.error('無法啟動 Chromium（已嘗試全部 GPU 後端）'); process.exit(2); }
const page = await browser.newPage({ viewport: { width: 1600, height: 900 } });
const url = pathToFileURL(path.resolve(deck)).href;
const errs = [];
page.on('pageerror', e => errs.push(e.message));
page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });

await page.goto(url + '?shot=1');
await page.waitForFunction('window.__ready === true', null, { timeout: 60000 });
const meta = await page.evaluate(() => window.__deck);
const shots = [], problems = [];
for (let i = 0; i < meta.slides.length; i++) {
  for (let b = 0; b < meta.slides[i].beats; b++) {
    await page.goto(`${url}?shot=${i + 1}&beat=${b}`);
    await page.waitForFunction('window.__ready === true', null, { timeout: 60000 });
    await page.evaluate(() => document.fonts.ready);
    const file = path.join(outDir, `${String(i + 1).padStart(2, '0')}-${b}.jpg`);
    await page.screenshot({ path: file, type: 'jpeg', quality: 82 });
    const audit = await page.evaluate(() => {
      const sl = document.querySelector('.slide.active'), out = [], st = document.getElementById('stage').getBoundingClientRect(), s = st.width / 1920;
      for (const el of sl.querySelectorAll('h2,p,li,.lbl,div')) {
        if (el.closest('.hide') || el.classList.contains('notes') || el.closest('.notes')) continue;
        const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
        const x = (r.left - st.left) / s, y = (r.top - st.top) / s, w = r.width / s, h = r.height / s;
        if (x < -1 || y < -1 || x + w > 1921 || y + h > 1081) out.push(`越界：${el.tagName.toLowerCase()}「${(el.textContent || '').trim().slice(0, 20)}」(${Math.round(x)},${Math.round(y)},${Math.round(w)}×${Math.round(h)})`);
        const fs = parseFloat(getComputedStyle(el).fontSize); if (el.childNodes.length && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && fs < 24) out.push(`字号 ${fs}px <24：「${el.textContent.trim().slice(0, 20)}」`);
      }
      for (const h of sl.querySelectorAll('h2:not(.hide)')) { const lh = parseFloat(getComputedStyle(h).lineHeight), lines = Math.round(h.getBoundingClientRect().height / s / lh); if (lines > 3) out.push(`标题折成 ${lines} 行：「${h.textContent.trim().slice(0, 20)}」`); }
      return out;
    });
    shots.push({ slide: i + 1, beat: b, scene: meta.slides[i].scene, file });
    audit.forEach(a => problems.push(`第 ${i + 1} 页第 ${b} 拍 ${a}`));
  }
}
await browser.close();

let contact = null;
try {
  const cols = 4;
  const listFile = path.join(outDir, '.contact_list.txt');
  fs.writeFileSync(listFile, shots.map(s => `file '${s.file.replace(/'/g, "'\\''")}'`).join('\n') + '\n');
  execFileSync('ffmpeg', [
    '-loglevel', 'error', '-y',
    '-f', 'concat', '-safe', '0', '-i', listFile,
    '-vf', `scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2:white,tile=${cols}x${Math.ceil(shots.length / cols)}:padding=6:color=white`,
    '-frames:v', '1',
    path.join(outDir, 'contact.jpg'),
  ]);
  fs.rmSync(listFile, { force: true });
  contact = path.join(outDir, 'contact.jpg');
} catch (e) { problems.push('（接触表没生成：' + (e.code === 'ENOENT' ? '没有 ffmpeg' : String(e.stderr || e.message).trim().slice(0, 120)) + '）'); }
const report = { deck: path.resolve(deck), gpu: activeGpu, shots: shots.length, contact, problems, pageErrors: [...new Set(errs)] };
fs.writeFileSync(path.join(outDir, 'shots.json'), JSON.stringify(report, null, 1));
console.log(JSON.stringify(report, null, 1));
process.exit(problems.filter(p => !p.startsWith('（')).length || report.pageErrors.length ? 1 : 0);
