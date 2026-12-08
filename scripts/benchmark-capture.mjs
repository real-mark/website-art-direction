import assert from 'node:assert/strict';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { join, resolve } from 'node:path';

const [tooling, planFile, evidenceFolder] = process.argv.slice(2);
assert.ok(tooling && planFile && evidenceFolder,
  'Use: node benchmark-capture.mjs <tooling-folder> <plan.json> <evidence-folder>');
const require = createRequire(join(resolve(tooling), 'package.json'));
const { chromium, devices } = require('playwright');
const plan = JSON.parse(await readFile(planFile, 'utf8'));
const profiles = JSON.parse(await readFile(new URL('../knowledge/profiles.json', import.meta.url), 'utf8'));
const profile = profiles[plan.profile];
assert.ok(profile, 'Set a supported profile: mobile, android, tablet or desktop.');
const device = profile.device ? devices[profile.device] : {};
assert.ok(device, 'Install Playwright with the device profile.');
const dimensions = plan.viewport ?? profile.viewport ?? device.viewport;
const url = new URL(plan.url);
assert.ok(['http:', 'https:'].includes(url.protocol) && !url.username && !url.password,
  'Use an HTTP(S) reference URL without credentials.');
assert.ok(Array.isArray(plan.steps) && plan.steps.length > 0 && plan.steps.length <= 12,
  'Capture between one and twelve useful states.');
const actions = ['click', 'press', 'hover', 'pointer', 'scrollY'];
assert.ok(actions.every(action => !(action in plan.steps[0])), 'Start with an observation.');
assert.equal(new Set(plan.steps.map(step => step.name)).size, plan.steps.length,
  'Give each capture a unique name.');
for (const step of plan.steps) {
  assert.match(step.name, /^[a-z0-9-]+$/);
  assert.ok(step.target && actions.filter(action => action in step).length <= 1,
    'Set one target and at most one action.');
}

await mkdir(evidenceFolder, { recursive: true });
const browser = await chromium.launch({ channel: plan.channel });
try {
  const page = await browser.newPage({
    ...device,
    viewport: dimensions,
    deviceScaleFactor: 1,
    isMobile: profile.touch,
    hasTouch: profile.touch,
    reducedMotion: plan.reducedMotion ?? 'no-preference'
  });
  page.setDefaultTimeout(10_000);
  const errors = [];
  const failedRequests = [];
  if (plan.earlyCapture) {
    const reportFailure = (url, failure) => {
      const { origin, pathname } = new URL(url);
      failedRequests.push({ url: origin + pathname, failure });
    };
    page.on('pageerror', error => errors.push(error.message));
    page.on('console', message => {
      if (message.type() === 'error') errors.push(message.text());
    });
    page.on('requestfailed', request => reportFailure(request.url(), request.failure()?.errorText));
    page.on('response', response => {
      if (response.status() >= 400) reportFailure(response.url(), response.status());
    });
  }
  const response = await page.goto(url.href, { waitUntil: 'domcontentloaded', timeout: 45_000 });
  assert.ok(response?.ok(), 'Reference page returned an unsuccessful response.');
  if (plan.earlyCapture) {
    const session = await page.context().newCDPSession(page);
    try {
      const { data } = await session.send('Page.captureScreenshot', { format: 'png' });
      await writeFile(join(evidenceFolder, 'early.png'), Buffer.from(data, 'base64'));
    } finally {
      await session.detach();
    }
  }
  await page.evaluate(() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 2000))]));
  const viewport = await page.evaluate(() => [innerWidth, innerHeight]);
  assert.deepEqual(viewport, [dimensions.width, dimensions.height], 'Verify actual CSS viewport.');
  await page.screenshot({ path: join(evidenceFolder, 'context.png'), animations: 'disabled' });
  const states = [];
  for (const step of plan.steps) {
    if (step.click) {
      const control = page.locator(step.click);
      if (profile.touch) await control.tap();
      else await control.click();
    }
    if (step.press) {
      if (step.press.selector) await page.locator(step.press.selector).press(step.press.key);
      else await page.keyboard.press(step.press.key);
    }
    if (step.hover || step.pointer) {
      assert.ok(!profile.touch, 'Use the desktop profile for pointer hover.');
      if (step.hover) await page.locator(step.hover).hover();
      else await page.mouse.move(step.pointer.x, step.pointer.y);
    }
    if (step.sampleAfterMs !== undefined) {
      assert.ok(Number.isInteger(step.sampleAfterMs) && step.sampleAfterMs >= 0 && step.sampleAfterMs <= 1500);
    }
    if ('scrollY' in step) await page.evaluate(y => window.scrollTo({ top: y, behavior: 'instant' }), step.scrollY);
    if (step.sampleAfterMs) await page.waitForTimeout(step.sampleAfterMs);
    const target = page.locator(step.target);
    const measure = element => {
      const css = getComputedStyle(element);
      const bounds = element.getBoundingClientRect();
      return {
        tag: element.tagName.toLowerCase(),
        expanded: element.getAttribute('aria-expanded'),
        controls: element.getAttribute('aria-controls'),
        focused: element === document.activeElement,
        width: Math.round(bounds.width),
        height: Math.round(bounds.height),
        x: Math.round(bounds.x),
        y: Math.round(bounds.y),
        lineHeight: css.lineHeight,
        fontFamily: css.fontFamily,
        gap: css.gap,
        padding: css.padding,
        display: css.display,
        gridTemplateColumns: css.gridTemplateColumns,
        transform: css.transform,
        opacity: css.opacity,
        boxShadow: css.boxShadow,
        transitionDuration: css.transitionDuration,
        transitionTimingFunction: css.transitionTimingFunction,
        scrollY: Math.round(window.scrollY),
        position: css.position,
        top: css.top,
        fontSize: css.fontSize,
        fontWeight: css.fontWeight,
        color: css.color,
        backgroundColor: css.backgroundColor,
        borderRadius: css.borderRadius
      };
    };
    if (step.expect) {
      await page.waitForFunction(({ selector, field, value }) => {
        const element = document.querySelector(selector);
        return element && (field === 'expanded' ? element.getAttribute('aria-expanded')
          : field === 'focused' ? element === document.activeElement : undefined) === value;
      }, { selector: step.target, ...step.expect });
    }
    const observed = await target.evaluate(measure);
    if ('panelVisible' in step) {
      assert.ok(observed.controls, 'The measured control must reference a panel.');
      const panel = page.locator('[id=' + JSON.stringify(observed.controls) + ']');
      assert.equal(await panel.isVisible(), step.panelVisible, 'Verify actual panel visibility.');
    }
    const screenshot = step.crop
      ? page.locator(step.crop)
      : target;
    const filename = step.name + '.png';
    if (step.viewportCapture || 'scrollY' in step) await page.screenshot({ path: join(evidenceFolder, filename) });
    else await screenshot.screenshot({ path: join(evidenceFolder, filename), animations: plan.motion ? 'allow' : 'disabled' });
    states.push({ name: step.name, action: actions.find(action => action in step) ?? 'observe',
      observed, screenshot: filename });
  }
  const report = { url: page.url(), browser: browser.version(),
    playwright: require('playwright/package.json').version, viewport,
    profile: plan.profile, emulated: true, device: profile.device ?? null,
    touch: profile.touch, userAgent: await page.evaluate(() => navigator.userAgent), reducedMotion: plan.reducedMotion ?? 'no-preference', states };
  if (plan.earlyCapture) {
    report.diagnostics = await page.evaluate(() => ({
      horizontalOverflow: document.documentElement.scrollWidth - innerWidth,
      loadedFonts: [...new Set([...document.fonts].filter(font => font.status === 'loaded').map(font => font.family))],
      brokenImages: [...document.images].filter(image => image.complete && !image.naturalWidth).length,
      videos: [...document.querySelectorAll('video')].map(video => ({
        paused: video.paused, readyState: video.readyState, hasPoster: Boolean(video.poster)
      }))
    }));
    Object.assign(report.diagnostics, { errors, failedRequests });
  }
  await writeFile(join(evidenceFolder, 'evidence.json'), JSON.stringify(report, null, 2) + '\n');
  console.log('Captured ' + states.length + ' states. Open ' + join(evidenceFolder, 'evidence.json'));
} finally {
  await browser.close();
}
