const commands = {home: 'Open home', files: 'Open files', notes: 'Open notes',
  rename: 'Rename document', delete: 'Delete document', logs: 'Open logs'};

class Palette {
  request = 0;
  ticket = 0;
  open(text) {
    this.text = text.toLowerCase();
    this.rows = ['home', 'files', 'notes', 'rename', 'delete'].filter(id =>
      commands[id].toLowerCase().includes(this.text));
    this.index = 0;
    return ++this.request;
  }
  results(request, ids) {
    this.rows = [...new Set([...ids, ...this.rows])];
  }
  withdraw(id) { this.rows = this.rows.filter(row => row !== id); }
  view() { return {rows: [...this.rows], selected: this.rows[this.index]}; }
  choose(index) { this.index = index; }
  point(index) { this.choose(index); }
  down(index) { this.choose(index); }
  up(index) { this.choose(index); return this.dispatch(); }
  press() {}
  release() { return this.dispatch(); }
  dispatch() {
    const id = this.view().selected;
    if (id) return {id, serial: ++this.ticket};
  }
  finish(ticket, status) {}
}
module.exports = Palette;
