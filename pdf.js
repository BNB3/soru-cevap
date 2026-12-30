// Hazır denemelerin PDF'lerini üretir: pdf/deneme-N.pdf
// Uygulama açıkken çalıştır:  node pdf.js   (Playwright ve Chrome gerekir)
// Denemeler değişince: python icerik.py, go build, node pdf.js, sonra yeniden go build.
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
(async () => {
  const b = await chromium.launch({ channel: 'chrome', args: ['--no-sandbox'] });
  const p = await b.newPage();
  await p.goto('http://127.0.0.1:47617/');
  await p.waitForSelector('h1');
  for (const id of await p.evaluate(() => S.testler.filter(t => t.tur === 'deneme').map(t => t.id))) {
    await p.evaluate(id => { const t = test(id); kagit('Çözgü · ' + t.baslik, t.aciklama, t.sorular); document.title = 'Çözgü · ' + t.baslik; }, id);
    await p.pdf({ path: `${__dirname}/pdf/${id}.pdf`, preferCSSPageSize: true, printBackground: true });
    console.log(id);
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
