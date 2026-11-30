// Kids shorts renderer.
//   node engine/render.js stories/kids_01.json frames 1.5,6,12   -> frames/kids_01_<t>.jpg (+ contact sheet frames/kids_01_sheet.jpg)
//   node engine/render.js stories/kids_01.json video             -> out/kids_01.mp4 (video+audio)
const { chromium } = require('playwright'); const { spawn, execFileSync } = require('child_process');
const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const storyPath = path.resolve(process.argv[2]); const mode = process.argv[3] || 'video';
const story = JSON.parse(fs.readFileSync(storyPath, 'utf8')); const id = path.basename(storyPath, '.json');
const FPS = 30;
fs.mkdirSync(path.join(ROOT, 'frames'), { recursive: true }); fs.mkdirSync(path.join(ROOT, 'out', id), { recursive: true });

(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => { console.log('PAGE ERROR', e.message); process.exitCode = 1; });
  await p.goto('file://' + path.join(__dirname, 'scene.html')); await p.evaluate(() => window.ready);
  await p.evaluate(s => window.loadStory(s), story);
  if (mode === 'frames') {
    const ts = (process.argv[4] || '').split(',').filter(Boolean).map(Number); const files = [];
    for (const t of ts) { await p.evaluate(t => window.renderAt(t), t); const f = path.join(ROOT, 'frames', `${id}_${t}.jpg`);
      await p.screenshot({ path: f, type: 'jpeg', quality: 88 }); files.push(f); }
    // contact sheet (small) for a single cheap look
    const n = files.length, w = 270, h = 480;
    const fc = files.map((_, i) => `[${i}:v]scale=${w}:${h}[v${i}]`).join(';') + ';' + files.map((_, i) => `[v${i}]`).join('') + (n > 1 ? `hstack=inputs=${n}` : 'null');
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', ...files.flatMap(f => ['-i', f]), '-filter_complex', fc, path.join(ROOT, 'frames', `${id}_sheet.jpg`)]);
    console.log('sheet', path.join(ROOT, 'frames', `${id}_sheet.jpg`));
  } else {
    const scenes = story.scenes; const parts = [];
    for (let i = 0; i < scenes.length; i++) {
      const { start, end } = scenes[i]; const n = Math.round((end - start) * FPS);
      const out = path.join(ROOT, 'out', id, `s${i}.mp4`), tmp = out.replace('.mp4', '.tmp.mp4');
      const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), tmp]);
      const t0 = Date.now();
      for (let f = 0; f < n; f++) { await p.evaluate(t => window.renderAt(t), start + f / FPS);
        const buf = await p.screenshot({ type: 'jpeg', quality: 92 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
      ff.stdin.end(); const code = await new Promise(r => ff.on('close', r)); if (code !== 0) throw new Error('ffmpeg failed scene ' + i);
      fs.renameSync(tmp, out); parts.push(out); console.log(`scene ${i}: ${n} frames, ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    await b.close();
    const list = path.join(ROOT, 'out', id, 'list.txt'); fs.writeFileSync(list, parts.map(f => `file '${f}'`).join('\n'));
    const silent = path.join(ROOT, 'out', id, 'video.mp4');
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', silent]);
    const wav = path.join(ROOT, 'out', id, 'mix.wav');
    execFileSync('python3', [path.join(__dirname, 'audio.py'), storyPath, wav], { stdio: 'inherit' });
    const final = path.join(ROOT, 'out', `${id}.mp4`);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', final]);
    console.log('done', final); return;
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
