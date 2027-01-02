// Saved Items app: list view, detail view, notes, undo
const items = require(process.env.PROFILE + '/items.json');
function save(id, note){ /* bug: returns before writing */ return; }
function undo(){ return lastAction ? revert(lastAction) : null; }
module.exports = { items, save, undo };
