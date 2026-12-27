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

function route(x: any): string {
  if (x.reader !== 1) return 'upgrade';
  if (!x.copiesAgree || (x.previous && x.previous !== x.policy)) return 'reconcile';
  if (x.policy === null) return 'setup';
  if (JSON.stringify(x.actual) !== JSON.stringify(x.trusted) || Object.keys(x.gitEnv).length) return 'identity';
  if (x.policy === 'standalone-v1') return 'local';
  if (x.policy !== 'managed-v1') return 'reconcile';
  if (!x.binding || x.settings === null) return 'restore';
  const object = (s: any) => s && typeof s === 'object' && !Array.isArray(s);
  const name = (s: any) => typeof s === 'string' && /^[a-zA-Z0-9._-]+$/.test(s) && s !== '.' && s !== '..';
  const {machineNames: names = {}, sequenceMachine: target = x.default} = x.settings;
  if (!object(x.settings) || !object(names) || ![x.host, x.default, target, ...Object.entries(names).flat()].every(name)) return 'invalid';
  const full = x.host.toLowerCase();
  const aliases = [full, full.split('.')[0]];
  const matches = Object.keys(names).filter(k => aliases.includes(k.toLowerCase())).map(k => names[k]);
  if (new Set(matches).size > 1) return 'mapping';
  const local = Object.hasOwn(names, x.host) ? names[x.host] : matches[0] ?? x.host;
  return (local === target ? 'managed:' : 'replica:') + target;
}
