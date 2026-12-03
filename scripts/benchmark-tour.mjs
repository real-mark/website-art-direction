import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { access, appendFile, mkdir, mkdtemp, open, readFile, unlink, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { homedir } from 'node:os';
import { join, resolve } from 'node:path';

const [folder, command, ...args] = process.argv.slice(2);
assert.ok(folder && command, 'Use: node benchmark-tour.mjs <session-folder> <command>');
const root = resolve(folder);
const stateFile = join(root, 'tour.json');
const lockFile = join(root, 'operation.lock');
const codex = process.env.CODEX_HOME || join(homedir(), '.codex');
const delay = ms => new Promise(resolveDelay => setTimeout(resolveDelay, ms));
const exists = async path => { try { await access(path); return true; } catch (error) {
  if (error.code !== 'ENOENT') throw error; return false;
} };
const readJson = async path => JSON.parse(await readFile(path, 'utf8'));
const event = async data => appendFile(join(root, 'journal.jsonl'),
  JSON.stringify({ at: new Date().toISOString(), ...data }) + '\n', 'utf8');
const store = async state => writeFile(stateFile, JSON.stringify(state, null, 2) + '\n', 'utf8');
const driver = value => {
  assert.ok(['user', 'agent'].includes(value), 'Choose user or agent.');
  return value;
};

function webUrl(value) {
  const url = new URL(value);
  assert.ok(['http:', 'https:'].includes(url.protocol) && !url.username && !url.password,
    'Use an HTTP(S) page without embedded credentials.');
  return url;
}

function sourceUrl(value) {
  const url = webUrl(value);
  return url.origin + url.pathname;
}

async function loadPlaywright() {
  const tooling = process.env.WEBSITE_TOUR_PLAYWRIGHT ||
    (await readFile(join(codex, 'website-art-direction-playwright.txt'), 'utf8')).trim();
  return createRequire(join(resolve(tooling), 'package.json'))('playwright');
}

async function chromeExecutable() {
  const candidates = [
    process.env.WEBSITE_TOUR_CHROME,
    ...[process.env.ProgramFiles, process.env['ProgramFiles(x86)'], process.env.LOCALAPPDATA]
      .filter(Boolean).map(root => join(root, 'Google', 'Chrome', 'Application', 'chrome.exe')),
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium'
  ].filter(Boolean);
  for (const file of candidates) if (await exists(file)) return file;
  throw Error('Chrome was not found. Set WEBSITE_TOUR_CHROME to its executable path.');
}

async function cdpPort(profile) {
  const file = join(profile, 'DevToolsActivePort');
  for (let attempt = 0; attempt < 60; attempt++) {
    if (await exists(file)) {
      const [value] = (await readFile(file, 'utf8')).split(/\r?\n/);
      const port = Number(value);
      if (Number.isInteger(port) && port > 0 && port <= 65535) return port;
    }
    await delay(200);
  }
  throw Error('Chrome did not enable the local tour connection. Close the tour window and try a new session folder.');
}

async function attach(port) {
  assert.ok(Number.isInteger(port) && port > 0 && port <= 65535, 'Invalid local tour port.');
  const { chromium } = await loadPlaywright();
  return chromium.connectOverCDP('http://127.0.0.1:' + port,
    { timeout: 6500, isLocal: true, noDefaults: true });
}

async function targetId(context, page) {
  const session = await context.newCDPSession(page);
  try {
    return (await session.send('Target.getTargetInfo')).targetInfo.targetId;
  } finally {
    await session.detach();
  }
}

async function tourPage(browser, state) {
  const context = browser.contexts()[0];
  assert.ok(context, 'The tour session is no longer available.');
  for (const page of context.pages()) {
    if (await targetId(context, page) === state.target) return page;
  }
  throw Error('The designated tour tab was closed. Start a new tour in a new session folder.');
}

async function windowTabs(browser, state) {
  const cdp = await browser.newBrowserCDPSession();
  try {
    const { targetInfos } = await cdp.send('Target.getTargets');
    const known = targetInfos.find(tab => tab.targetId === state.target);
    if (!state.window) {
      assert.ok(known, 'The original tab was closed before window tracking started.');
      state.window = (await cdp.send('Browser.getWindowForTarget', { targetId: known.targetId })).windowId;
      await store(state);
    }
    const tabs = [];
    for (const tab of targetInfos.filter(item => item.type === 'page')) {
      const host = await cdp.send('Browser.getWindowForTarget', { targetId: tab.targetId }).catch(() => null);
      if (host?.windowId !== state.window) continue;
      const publicPage = /^https?:/.test(tab.url) &&
        !/[/](account|login|signin|sign-in|checkout|orders|profile|billing|oauth)([/#?]|$)/i.test(tab.url);
      tabs.push({ id: tab.targetId, source: publicPage ? sourceUrl(tab.url) : null,
        selected: tab.targetId === state.target });
    }
    return tabs;
  } finally {
    await cdp.detach();
  }
}

async function observeWindow(browser, state) {
  if (command === 'tabs') {
    console.log(JSON.stringify(await windowTabs(browser, state)));
    return;
  }
  const seconds = Number(args[0] ?? 15);
  assert.ok(Number.isInteger(seconds) && seconds >= 1 && seconds <= 30,
    'Use a window watch of 1 to 30 seconds.');
  const end = Date.now() + seconds * 1000;
  let previous;
  do {
    const tabs = (await windowTabs(browser, state)).filter(tab => tab.source);
    const current = JSON.stringify(tabs);
    if (current !== previous) {
      await event({ type: 'public-tab-list', tabs });
      console.log(current);
      previous = current;
    }
    await delay(Math.min(750, Math.max(0, end - Date.now())));
  } while (Date.now() < end);
}

async function start() {
  assert.ok(!(await exists(stateFile)), 'Use a new session folder for a new tour.');
  const lead = driver(args[1] ?? 'user');
  const url = webUrl(args[0]);
  await loadPlaywright();
  const executable = await chromeExecutable();
  const profile = await mkdtemp(join(root, 'chrome-profile-'));
  const options = ['--user-data-dir=' + profile, '--remote-debugging-port=0',
    '--remote-debugging-address=127.0.0.1', '--no-first-run', '--no-default-browser-check',
    '--disable-extensions', '--new-window', url.href];
  const child = spawn(executable, options, { detached: true, stdio: 'ignore', windowsHide: true });
  await new Promise((ok, fail) => {
    child.once('spawn', ok);
    child.once('error', fail);
  });
  child.unref();
  let browser;
  try {
    const port = await cdpPort(profile);
    browser = await attach(port);
    const context = browser.contexts()[0];
    const page = context?.pages()[0] ?? await context?.waitForEvent('page', { timeout: 5000 });
    assert.ok(page, 'No tour tab was opened.');
    const state = { owner: lead, status: 'active', port, target: await targetId(context, page) };
    await store(state);
    await windowTabs(browser, state);
    await event({ type: 'start', driver: lead, source: sourceUrl(url.href) });
    console.log('Tour is ready. Driver: ' + lead);
  } catch (error) {
    if (child.exitCode === null) child.kill();
    throw error;
  } finally {
    await browser?.close();
  }
}

function measure(element) {
  const css = getComputedStyle(element);
  const rect = element.getBoundingClientRect();
  const box = Object.fromEntries(['x','y','width','height'].map(key => [key, Math.round(rect[key])]));
  return { tag: element.tagName.toLowerCase(), role: element.getAttribute('role'), box,
    expanded: element.getAttribute('aria-expanded'), controls: element.getAttribute('aria-controls'),
    focused: element === document.activeElement, scrollY: Math.round(window.scrollY),
    styles: Object.fromEntries(['position','display','color','backgroundColor','fontFamily','fontSize',
      'fontWeight','lineHeight','gap','padding','borderRadius','boxShadow','transitionDuration',
      'transitionTimingFunction','transform','opacity','gridTemplateColumns'].map(key => [key, css[key]])) };
}

async function inspect(page, spec) {
  const target = page.locator(spec.target);
  const observed = await target.evaluate(measure);
  const panel = observed.controls ? await page.locator('[id=' + JSON.stringify(observed.controls) + ']').isVisible() : null;
  return { observed, panel, viewport: await page.evaluate(() => [innerWidth, innerHeight]) };
}

async function matchedRules(page, selector) {
  const client = await page.context().newCDPSession(page);
  try {
    await client.send('DOM.enable');
    await client.send('CSS.enable');
    const { root } = await client.send('DOM.getDocument');
    const { nodeId } = await client.send('DOM.querySelector', { nodeId: root.nodeId, selector });
    assert.ok(nodeId, 'The CSS target was not found in the main page document.');
    const { matchedCSSRules = [] } = await client.send('CSS.getMatchedStylesForNode', { nodeId });
    return matchedCSSRules.filter(({ rule }) => rule.origin === 'regular').slice(-6).map(({ rule, matchingSelectors }) => ({
      selectors: matchingSelectors.map(index => rule.selectorList.selectors[index].text),
      line: rule.style.range ? rule.style.range.startLine + 1 : null
    }));
  } finally {
    await client.detach();
  }
}

async function check(page, planPath) {
  const plan = await readJson(planPath);
  assert.ok(Array.isArray(plan.steps) && plan.steps.length > 0 && plan.steps.length <= 6,
    'Use one to six agreed checks.');
  const states = [];
  for (const step of plan.steps) {
    assert.ok(step.target && typeof step.target === 'string', 'Set one unique CSS target.');
    const actions = ['click','hover','press','scrollY'].filter(key => key in step);
    assert.ok(actions.length <= 1, 'Use at most one action per check.');
    if (step.click) {
      const control = page.locator(step.click);
      const blocked = await control.evaluate(element => {
        const text = [element.getAttribute('aria-label'), element.textContent].join(' ');
        return element.closest('form, [type=submit], a[href]') ||
          /buy now|purchase|checkout|place order|confirm booking|sign in|sign up|subscribe|pay now/i.test(text)
          ? true : false;
      });
      assert.ok(!blocked, 'Use an agreed non-transactional control outside forms.');
      await control.click();
    }
    if (step.hover) await page.locator(step.hover).hover();
    if (step.press) {
      assert.ok(['Escape','Tab','Shift+Tab','ArrowDown','ArrowUp','ArrowLeft','ArrowRight'].includes(step.press),
        'Use a navigation or dismissal key.');
      await page.keyboard.press(step.press);
    }
    if ('scrollY' in step) {
      assert.ok(Number.isInteger(step.scrollY) && step.scrollY >= 0, 'Use a non-negative CSS scroll position.');
      await page.evaluate(y => window.scrollTo({ top: y, behavior: 'instant' }), step.scrollY);
    }
    const state = await inspect(page, step);
    const tests = [];
    for (const [field, expected] of Object.entries(step.expect ?? {})) {
      assert.ok(['expanded','focused','panel'].includes(field), 'Use expanded, focused, or panel.');
      const actual = field === 'panel' ? state.panel : state.observed[field];
      tests.push({ field, expected, actual, passed: actual === expected });
    }
    states.push({ action: actions[0] ?? 'observe', ...state, tests });
  }
  const verdicts = states.flatMap(item => item.tests);
  const verdict = !verdicts.length ? 'observed' : verdicts.every(test => test.passed) ? 'verified' : 'failed';
  const data = { type: 'agent-check', source: sourceUrl(page.url()), verdict, states };
  await event(data);
  console.log(JSON.stringify({ verdict, source: data.source,
    tests: verdicts.length, failures: verdicts.filter(test => !test.passed),
    evidence: 'journal.jsonl' }));
  if (verdict === 'failed') process.exitCode = 1;
}

async function main() {
  await mkdir(root, { recursive: true });
  const lock = await open(lockFile, 'wx').catch(error => {
    if (error.code === 'EEXIST') throw Error('Another tour operation holds the session. Wait for it to finish.');
    throw error;
  });
  try {
    if (command === 'start') return await start();
    const state = await readJson(stateFile);
    if (command === 'status') {
      console.log(JSON.stringify({ status: state.status, driver: state.owner }));
      return;
    }
    assert.equal(state.status, 'active', 'This tour has ended.');
    if (command === 'note') {
      const note = (await readFile(args[0], 'utf8')).trim();
      assert.ok(note && note.length <= 6000, 'Use a short, approved user note.');
      await event({ type: 'user-opinion', source: sourceUrl(args[1]), note });
      console.log('Saved the user note in the local tour journal.');
      return;
    }
    if (command === 'handoff') {
      const next = driver(args[0]);
      assert.notEqual(next, state.owner, 'That person already drives.');
      await event({ type: 'handoff', from: state.owner, to: next });
      await store({ ...state, owner: next });
      console.log('Driver: ' + next);
      return;
    }
    if (command === 'tabs' || command === 'watch') {
      const browser = await attach(state.port);
      try { await observeWindow(browser, state); } finally { await browser.close(); }
      return;
    }
    assert.equal(state.owner, 'agent', 'The user drives. Wait for an explicit handoff.');
    assert.ok(['go','capture','check','select','end'].includes(command), 'Unknown tour command.');
    const browser = await attach(state.port);
    try {
      if (command === 'end') {
        const session = await browser.newBrowserCDPSession();
        await session.send('Browser.close');
        await store({ ...state, status: 'ended', owner: 'user' });
        await event({ type: 'end' });
        console.log('Tour ended. Keep the local journal for review.');
        return;
      }
      if (command === 'select') {
        const tab = (await windowTabs(browser, state)).find(item => item.id === args[0] && item.source);
        assert.ok(tab, 'Choose a public tab in the dedicated tour window.');
        await store({ ...state, target: tab.id });
        await event({ type: 'tab-selected', source: tab.source });
        console.log('Selected ' + tab.source);
        return;
      }
      const page = await tourPage(browser, state);
      page.setDefaultTimeout(6500);
      if (command === 'go') {
        await page.goto(webUrl(args[0]).href, { waitUntil: 'domcontentloaded', timeout: 25000 });
        await event({ type: 'navigate', source: sourceUrl(page.url()) });
        console.log('Opened ' + sourceUrl(page.url()));
      } else if (command === 'check') {
        await check(page, args[0]);
      } else {
        const data = { type: 'agent-observation', source: sourceUrl(page.url()),
          ...await inspect(page, { target: args[0] }) };
        const options = args.slice(1);
        assert.ok(options.every(value => ['rules','screenshot'].includes(value)), 'Use rules, screenshot, or both.');
        if (options.includes('rules')) data.matchedRules = await matchedRules(page, args[0]);
        if (options.includes('screenshot')) {
          const filename = 'capture-' + Date.now() + '.png';
          await page.locator(args[0]).screenshot({ path: join(root, filename), animations: 'allow' });
          data.screenshot = filename;
        }
        await event(data);
        console.log(JSON.stringify(data));
      }
    } finally {
      await browser.close();
    }
  } finally {
    await lock.close();
    await unlink(lockFile);
  }
}

main().catch(error => {
  console.error('Tour: ' + error.message);
  process.exitCode = 1;
});
