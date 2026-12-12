// The fixture is a browser capture of the unmodified Retype output on zen.
// Retype resolves its navigation relative to the incoming browser path.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const sample = require('./fixtures/duplicate-path.json');
const head = fs.readFileSync('_includes/head.html', 'utf8');
const host = 'https://notes.debridmediamanager.com';
const script = head.match(/<script id="normalize-path">([\s\S]*?)<\/script>/)?.[1] || '';
function redirect(path) {
  const location = new URL(host + path);
  let replacement;
  location.replace = url => { replacement = String(url); };
  vm.runInNewContext(script, { URL, location });
  return replacement;
}
assert.ok(sample.links.every(link => new URL(link, host + sample.path).pathname.includes('//')));
for (const path of [sample.path, '/pt//rex///faq/', '/guides//index.html', '//example.org/x']) {
  const suffix = '?via=a//b&return=https://example.com/a#questions';
  const expected = host + path.replace(/\/{2,}/g, '/') + suffix;
  assert.equal(redirect(path + suffix), expected);
  assert.equal(redirect(expected.slice(host.length)), undefined);
}
for (const path of ['/', '/pt/', '/a%2Fb/', '/rex/?a=//x#//', '/guides/real-debrid-plex/']) {
  assert.equal(redirect(path), undefined);
}
console.log('Duplicate paths normalize on the notes origin and preserve query and fragment.');

// Retype can reinsert an old History link on a clean page.
const normalize = head.match(/<script id="normalize-links">([\s\S]*?)<\/script>/)?.[1] || '';
const location = new URL(host + '/zurg/guides/torbox-jellyfin/');
const old = new URL(sample.links[0], location);
const links = [old, new URL('https://example.org/a//b'), new URL('/pt//dmm/?q=//a#demo', location)];
let insert;
class MutationObserver {
  constructor(callback) { insert = callback; }
  observe() {}
}
const document = { documentElement: {}, querySelectorAll: () => links };
vm.runInNewContext(normalize, {URL, location, document, MutationObserver});
if (insert) insert([{addedNodes:[{nodeType:1, matches:()=>false, querySelectorAll:()=>links}]}]);
assert.equal(old.href, location.href);
assert.equal(links[1].href, 'https://example.org/a//b');
assert.equal(links[2].href, host+'/pt/dmm/?q=//a#demo');
