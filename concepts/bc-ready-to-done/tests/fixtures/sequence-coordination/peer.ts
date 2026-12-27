// A Bun contender, not a dashboard implementation.
import { dlopen, FFIType } from 'bun:ffi';
import { appendFileSync, constants, fstatSync, lstatSync, openSync, readSync } from 'node:fs';

const [file, identity, action] = Bun.argv.slice(2);
if (file === "routes") {
  console.log(JSON.stringify((await Bun.stdin.json()).map(route)));
  process.exit(0);
}
const { flock } = dlopen(process.platform === 'darwin' ? '/usr/lib/libSystem.B.dylib' : 'libc.so.6', {
  flock: {args: [FFIType.i32, FFIType.i32], returns: FFIType.i32},
}).symbols;
function barrier(message: string) {
  console.log(message);
  readSync(0, Buffer.alloc(1));
}
if (file === 'rank') {
  const {rank} = await import('./rank');
  rank(identity, action, flock);
  process.exit(0);
}
barrier('ready');
if (lstatSync(file).isSymbolicLink()) process.exit(3);
const fd = openSync(file, constants.O_RDWR | constants.O_NOFOLLOW);
const st = fstatSync(fd, {bigint: true});
if (!st.isFile() || `${st.dev}:${st.ino}` !== identity || st.ino !== lstatSync(file, {bigint:true}).ino) process.exit(3);
if (flock(fd, 2 | 4) !== 0) process.exit(2); // LOCK_EX | LOCK_NB
if (action === "line-save") {
  const state = await Bun.file(".git/bc-drain/write-status.json").json();
  if (state.phase !== "idle") process.exit(4);
  appendFileSync("work/sequence.md", "draft");
}
appendFileSync('wins', action + '\n');
if (action === 'child') Bun.spawn(['sleep', '2'], {stdout:'ignore', stderr:'ignore'}).unref();
barrier('held');

function route(x: any): [string, string[]] {
  const standalone = x.policy === 'standalone-v1';
  const read = ['read'];
  const rank = ['read', 'rank'];
  if (Object.keys(x.gitEnv).length) return ['identity', read];
  if (x.policy === null) return x.registered || x.status ? ['reconcile', read] : ['setup', rank];
  if ((!standalone && x.policy !== 'managed-v1') || (standalone && x.status)) return ['reconcile', read];
  if (!x.registered) return ['identity', standalone ? rank : read];
  if (x.policy === 'managed-v1' && x.reader !== 1) return ['upgrade', read];
  if (!x.copiesAgree || (x.previous && x.previous !== x.policy)) return ['reconcile', read];
  if (x.actual[0] !== x.trusted[0] || x.actual[1] !== x.trusted[1]) return ['identity', read];
  if (x.actual[2] !== x.trusted[2]) return ['identity', standalone ? rank : read];
  if (x.reader !== 1) return ['upgrade', rank];
  if (standalone) return ['local', [...rank, 'line', 'run']];
  if (!x.binding || x.settings === null) return ['restore', read];
  const object = (s: any) => s && typeof s === 'object' && !Array.isArray(s);
  const name = (s: any) => typeof s === 'string' && /^[a-zA-Z0-9._-]+$/.test(s) && s !== '.' && s !== '..';
  if (!object(x.settings)) return ['invalid', read];
  if ('version' in x.settings && x.settings.version !== 1) return ['upgrade', read];
  const {machineNames: names = {}, sequenceMachine: target = x.default} = x.settings;
  if (!object(names) || ![x.host, x.default, target, ...Object.entries(names).flat()].every(name)) return ['invalid', read];
  const full = x.host.toLowerCase();
  const aliases = [full, full.split('.')[0]];
  const matches = Object.keys(names).filter(k => aliases.includes(k.toLowerCase())).map(k => names[k]);
  if (new Set(matches).size > 1) return ['mapping', read];
  const local = Object.hasOwn(names, x.host) ? names[x.host] : matches[0] ?? x.host;
  return [(local === target ? 'managed:' : 'replica:') + target, read];
}
