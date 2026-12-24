// Runs the real relay code (relay/worker.js) on this computer with everything kept in memory. Only for the sync checks.
//   node tools/qa/relay_local.mjs <port>
import http from "node:http";
import fs from "node:fs";
const src = fs.readFileSync(new URL("../../relay/worker.js", import.meta.url), "utf8");
const W = await import("data:text/javascript;base64," + Buffer.from(src).toString("base64"));
const storage = () => { const m = new Map(); return {
  async get(k) { return Array.isArray(k) ? new Map(k.filter(x => m.has(x)).map(x => [x, m.get(x)])) : m.get(k); },
  async put(k, v) { if (typeof k === "object") for (const x in k) m.set(x, structuredClone(k[x])); else m.set(k, structuredClone(v)); },
  async delete(k) { for (const x of [].concat(k)) m.delete(x); }, async deleteAll() { m.clear(); }, async setAlarm() {}, async deleteAlarm() {}, async getAlarm() { return null; } }; };
const env = { MAX_BOXES: "500" };
const ns = C => { const all = new Map(); return { idFromName: n => n, get: n => { if (!all.has(n)) all.set(n, { o: new C({ storage: storage(), blockConcurrencyWhile: f => f() }, env), q: Promise.resolve() });
  const x = all.get(n); return { fetch: (r, i) => x.q = x.q.catch(() => {}).then(() => x.o.fetch(r instanceof Request ? r : new Request(r, i))) }; } }; };
Object.assign(env, { BOX: ns(W.Box), REG: ns(W.Reg), PUSH: ns(W.Push) });
http.createServer(async (q, s) => {
  const parts = []; for await (const c of q) parts.push(c); const body = Buffer.concat(parts);
  const r = await W.default.fetch(new Request(`http://127.0.0.1${q.url}`, { method: q.method, headers: q.headers, ...(body.length ? { body } : {}) }), env);
  s.writeHead(r.status, Object.fromEntries(r.headers)); s.end(Buffer.from(await r.arrayBuffer()));
}).listen(Number(process.argv[2]), "127.0.0.1", () => console.log("ready"));
