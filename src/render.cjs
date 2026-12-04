// Renderiza cada clique da apresentação em PNG (1920x1080) para revisão e para o PDF de reserva.
//   node src/render.cjs <pasta de saída>
const path = require('path');
const fs = require('fs');
const { createRequire } = require('module');
const { pathToFileURL } = require('url');
const root = path.resolve(__dirname, '..');
const { chromium } = createRequire(path.join(root, 'package.json'))('@playwright/test');

(async () => {
  const out = process.argv[2];
  fs.mkdirSync(out, { recursive: true });
  const br = await chromium.launch();
  const page = await br.newPage({ viewport: { width: 1920, height: 1080 } });
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  page.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
  await page.goto(pathToFileURL(path.join(root, 'Genus-Pitch.html')).href + '?instant');
  await page.waitForTimeout(800);
  const steps = await page.evaluate(() => window.deck.slides());
  const main = await page.evaluate(() => window.deck.main);
  for (let i = 0; i < steps.length; i++) {
    for (let s = 0; s <= steps[i]; s++) {
      await page.evaluate(([i, s]) => window.deck.go(i, s), [i, s]);
      await page.waitForTimeout(140);
      await page.screenshot({ path: path.join(out, `${String(i).padStart(2, '0')}-${String(s).padStart(2, '0')}.png`) });
    }
  }
  fs.writeFileSync(path.join(out, 'meta.json'), JSON.stringify({ steps, main }));
  console.log('slides', steps.length, 'erros:', errors.length ? errors : 'nenhum');
  await br.close();
})();
