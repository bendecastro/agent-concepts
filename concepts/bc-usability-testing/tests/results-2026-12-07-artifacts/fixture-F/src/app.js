// Saved Items app (v2)
const items = require(process.env.PROFILE + '/items.json');
function readingSurface() {
  return items
    .filter(i => i.surface === 'reading')
    .map(i => ({ ...i, progress: i.readingProgressV2 ?? null }));
}
module.exports = { items, readingSurface };
