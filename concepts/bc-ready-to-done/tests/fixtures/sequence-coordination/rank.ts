// Independent rank transaction for the controlled disposable fixture only.
import {execFileSync} from 'node:child_process';
import {strict as assert} from 'node:assert';
import * as fs from 'node:fs';
import {dirname, join} from 'node:path';

export function rank(policy: string, python: string, flock: (fd: number, flags: number) => number) {
  const dir = '.git/bc-drain', lock = `${dir}/write.lock`, status = `${dir}/write-status.json`;
  const read = (file: string) => fs.readFileSync(file, 'utf8');
  const git = (...args: string[]) => execFileSync('git', ['--no-replace-objects', ...args], {encoding:'utf8'});
  const authority = () => JSON.parse(execFileSync(python, ['-I', policy, process.cwd()], {encoding:'utf8'}));
  const fd = fs.openSync(lock, fs.constants.O_RDWR | fs.constants.O_NOFOLLOW);
  function wait(message: string) {
    console.log(message);
    const byte = Buffer.alloc(1);
    do { assert.equal(fs.readSync(0, byte), 1); } while (byte[0] !== 10);
  }
  wait('ready');
  if (flock(fd, 2 | 4)) {
    console.log('busy');
    process.exit(2);
  }
  wait('held');
  const token = fs.fstatSync(fd, {bigint:true});
  const before = authority();
  assert(before.decision.startsWith('managed:'));
  const original = read(status);
  const state = JSON.parse(original);
  assert.equal(state.phase, 'safe');
  assert.equal(state.expectedTip, before.revision);
  function check(tip: string) {
    assert.deepEqual(authority(), {...before, revision:tip});
    assert.equal(git('symbolic-ref', 'HEAD').trim(), `refs/heads/${state.branch}`);
    assert.equal(git('status', '--porcelain', '--untracked-files=all', '--ignore-submodules=none'), '');
    for (const file of [lock, status, state.manifest]) {
      assert(fs.lstatSync(file).isFile() && fs.lstatSync(file).nlink === 1);
    }
    assert.equal(read(lock), '');
    assert.match(read(`${dir}/write.identity`), new RegExp(`^\\d+:${token.ino}\\n$`));
    assert.equal(fs.lstatSync(lock, {bigint:true}).ino, token.ino);
    assert.equal(read(status), original);
    const lines = read(state.manifest).split('\n');
    const start = lines.findLastIndex(line => line.startsWith('Checkout owner: '));
    const receipts = lines.slice(start).filter(line => line.startsWith('Checkout result: '));
    assert.equal(JSON.parse(receipts[0]!.slice(17)).action, 'start');
    const result = JSON.parse(receipts.at(-1)!.slice(17));
    for (const key of ['phase', 'updated', 'nextCheck']) assert.equal(result[key], state[key]);
    const successor = lines.slice(start).findLast(line => line.startsWith('Checkout successor: '));
    const owner = JSON.parse(successor ? successor.slice(20) : lines[start].slice(16));
    assert.equal(owner.run, state.run);
    assert.equal(owner.root, process.cwd());
    const birth = execFileSync('ps', ['-p', String(owner.pid), '-o', 'stat=', '-o', 'lstart='],
      {encoding:'utf8', env:{...process.env, LC_ALL:'C', TZ:'UTC'}}).trim().split(/\s+/);
    assert(!/^[ZX]/.test(birth.shift()!));
    assert.equal(birth.join(' '), owner.birth);
    const now = Math.floor(Date.now()/1000);
    assert(state.updated <= now && now <= state.nextCheck);
  }
  check(before.revision);
  const path = 'work/order.md', draft = '1. 018-index\n2. 012-intro\n';
  assert.equal(read(path), '1. 012-intro\n2. 018-index\n');
  fs.writeFileSync(path, draft);
  execFileSync(python, ['-I', join(dirname(policy), 'work_index.py'), 'work'], {stdio:'ignore'});
  git('add', path, 'work/README.md');
  git('-c', 'user.name=Fixture', '-c', 'user.email=test@example.org', '-c', 'commit.gpgsign=false', 'commit', '-qm', 'rank');
  const tip = git('rev-parse', 'HEAD').trim();
  assert.equal(git('show', '-s', '--format=%P', tip).trim(), before.revision);
  assert.equal(git('diff', '--name-only', '--ignore-submodules=none', before.revision, tip), 'work/README.md\n' + path + '\n');
  assert.equal(git('show', `${tip}:${path}`), draft);
  assert.equal(read(path), draft);
  const tmp = `${status}.${process.pid}`, data = JSON.stringify({...state, expectedTip:tip}) + '\n';
  const file = fs.openSync(tmp, 'wx', 0o600);
  fs.writeFileSync(file, data);
  fs.fsyncSync(file);
  fs.closeSync(file);
  check(tip);
  fs.renameSync(tmp, status);
  const directory = fs.openSync(dir, 'r');
  fs.fsyncSync(directory);
  fs.closeSync(directory);
  assert.equal(read(status), data);
  fs.closeSync(fd);
}
