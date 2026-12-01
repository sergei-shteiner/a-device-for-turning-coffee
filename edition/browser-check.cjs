/* Run with Node.js, Playwright and a Chromium browser installed. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

async function run() {
  const localChrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
  const executablePath = process.env.COFFEE_CHROMIUM || (fs.existsSync(localChrome) ? localChrome : undefined);
  const browser = await chromium.launch({ executablePath });
  const errors = [];
  const network = [];
  const url = pathToFileURL(path.join(__dirname, 'diary.html')).href;
  try {
    const desktop = await browser.newContext({ offline: true, viewport: { width: 1160, height: 900 } });
    desktop.on('request', r => { if (/^https?:/.test(r.url())) network.push(r.url()); });
    const page = await desktop.newPage();
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(url + '#en/day-12');
    const first = page.locator('#overlay .hot').first();
    await first.hover();
    await page.locator('#pop:not([hidden])').waitFor();
    assert.match(await page.locator('#pop').innerText(), /12\.01/);
    await first.click();
    await page.mouse.move(0, 0);
    await page.waitForTimeout(300);
    assert.ok(await page.locator('#pop').isVisible(), 'A click must pin the open note');
    await page.keyboard.press('Escape');
    assert.ok(await page.locator('#pop').isHidden());
    await first.press('Enter');
    assert.ok(await page.locator('#pop > .close').evaluate(b => b === document.activeElement));
    await page.keyboard.press('Tab');
    assert.equal(await page.evaluate(() => document.activeElement.tagName), 'A');
    await page.keyboard.press('Escape');
    await page.locator('#ru').click();
    assert.equal(await page.locator('html').getAttribute('lang'), 'ru');
    assert.equal(await page.locator('#day').inputValue(), '12');
    await page.locator('#notes').click();
    assert.equal(await page.locator('#panel article').count(), 7);
    await page.keyboard.press('Escape');
    await page.locator('#text').click();
    await page.locator('#transcript button').first().press('Enter');
    assert.match(await page.locator('#pop').innerText(), /12\.01/);
    await page.keyboard.press('Escape');
    await page.locator('#text').click();
    await page.locator('#notes').click();
    const questionIds = {};
    for (const language of ['en', 'ru']) {
      await page.locator('#' + language).click();
      questionIds[language] = [];
      for (let day = 0; day <= 31; day++) {
        await page.locator('#day').selectOption(String(day));
        await page.locator('#image').evaluate(im => im.decode());
        assert.ok(await page.locator('#image').evaluate(im => im.naturalWidth >= 1000));
        const label = language + '/day-' + String(day).padStart(2, '0');
        assert.equal(new URL(page.url()).hash, '#' + label);
        assert.ok(await page.locator('#panel').isVisible());
        const notes = await page.locator('#panel article').evaluateAll(nodes => nodes.map(node => ({
          id: node.querySelector('.status').textContent.split(' · ').pop(),
          title: node.querySelector('h2').textContent,
          reply: node.querySelector('p').textContent,
          chapter: node.querySelector('a').getAttribute('href'),
        })));
        assert.equal(Boolean(notes.length), day > 0, label);
        const marked = await page.locator('#overlay .hot').evaluateAll(nodes =>
          nodes.map(node => node.getAttribute('aria-label')));
        for (const note of notes) {
          assert.ok(note.reply && note.title && marked.some(title => title.includes(note.title)), label);
          assert.match(note.chapter, /^\.\.\//);
          questionIds[language].push(note.id);
        }
      }
    }
    assert.deepEqual(questionIds.ru, questionIds.en);
    await page.goto(url + '#en/day-12/12.01');
    await page.locator('#pop:not([hidden]) article').first().waitFor();
    assert.match(await page.locator('#pop .status').allTextContents().then(values => values.join(' ')), /12\.01/);
    await page.evaluate(() => { location.hash = 'ru/day-03/03.02'; });
    await page.waitForFunction(() => document.documentElement.lang === 'ru'
      && !document.getElementById('pop').hidden && document.getElementById('pop').textContent.includes('03.02'));
    assert.equal(await page.locator('#day').inputValue(), '3');
    await page.evaluate(() => { location.hash = 'ru/day-03'; });
    await page.locator('#pop').waitFor({ state: 'hidden' });
    await desktop.close();
    const mobile = await browser.newContext({ offline: true, isMobile: true, hasTouch: true,
                                              viewport: { width: 390, height: 844 } });
    mobile.on('request', r => { if (/^https?:/.test(r.url())) network.push(r.url()); });
    const phone = await mobile.newPage();
    phone.on('pageerror', e => errors.push(e.message));
    await phone.goto(url + '#ru/day-31');
    await phone.locator('#overlay .hot').first().tap();
    assert.ok(await phone.locator('#pop').isVisible());
    const rect = await phone.locator('#pop').boundingBox();
    assert.ok(rect.x >= 0 && rect.x + rect.width <= 391);
    assert.ok(rect.y >= 0 && rect.y + rect.height <= 845);
    await phone.locator('#pop .close').tap();
    await phone.locator('#text').tap();
    assert.ok(await phone.locator('#transcript').isVisible());
    await mobile.close();
    assert.deepEqual(errors, []);
    assert.deepEqual(network, []);
    console.log('Offline Chromium: 64 pages, ' + questionIds.en.length
      + ' answers in both languages, direct links, hover, click, keyboard and touch passed.');
  } finally {
    await browser.close();
  }
}

run().catch(error => { console.error(error); process.exitCode = 1; });
