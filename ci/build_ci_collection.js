// Builds the CI collection: the main collection filtered to the regression list.
// Usage: node ci/build_ci_collection.js <collection.json> <regression_cases.txt> <out.json>
// Keeps collection-level scripts and variables (X-Student-Id header), every SETUP request,
// and the listed test cases, in collection order. Fails if a listed code is not in the collection,
// so a renamed request cannot silently drop out of CI.
const fs = require('fs');

const [src, listPath, out] = process.argv.slice(2);
if (!src || !listPath || !out) {
  console.error('Usage: node ci/build_ci_collection.js <collection.json> <regression_cases.txt> <out.json>');
  process.exit(2);
}

const wanted = new Set(
  fs.readFileSync(listPath, 'utf8').split(/\r?\n/).map((l) => l.trim()).filter((l) => l && !l.startsWith('#'))
);
const collection = JSON.parse(fs.readFileSync(src, 'utf8'));
const found = new Set();
const codeOf = (name) => name.split(' ')[0];

const filter = (items) => items
  .map((it) => {
    if (it.item) return { ...it, item: filter(it.item) };
    if (it.name.startsWith('SETUP')) return it;
    const code = codeOf(it.name);
    if (!wanted.has(code)) return null;
    found.add(code);
    return it;
  })
  .filter(Boolean);

collection.item = filter(collection.item);
const missing = [...wanted].filter((c) => !found.has(c));
if (missing.length) {
  console.error('Codes not found in collection: ' + missing.join(', '));
  process.exit(1);
}
fs.writeFileSync(out, JSON.stringify(collection, null, 2));
for (const f of collection.item) {
  const n = f.item.filter((i) => !i.name.startsWith('SETUP')).length;
  console.log(`${f.name}: ${n} test cases`);
}
