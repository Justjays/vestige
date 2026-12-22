// Runs for /video/* only (see _routes.json). Cloudflare Pages ignores Range requests,
// and Safari and iPhones won't play a video without them, so this answers them.
export default {
  async fetch(request, env) {
    const h = new Headers(request.headers); const range = h.get("Range"); h.delete("Range");
    const res = await env.ASSETS.fetch(new Request(request.url, { method: request.method, headers: h }));
    if (res.status !== 200) return res;
    const out = new Headers(res.headers);
    out.set("Accept-Ranges", "bytes"); out.set("Cache-Control", "public, max-age=604800"); out.set("X-Content-Type-Options", "nosniff");
    const m = /^bytes=(\d*)-(\d*)$/.exec(range || "");
    if (!m || (!m[1] && !m[2]) || request.method !== "GET") return new Response(res.body, { status: 200, headers: out });
    const buf = await res.arrayBuffer(), size = buf.byteLength;
    let start = m[1] ? +m[1] : Math.max(0, size - +m[2]), end = m[1] && m[2] ? Math.min(+m[2], size - 1) : size - 1;
    if (start >= size || start > end) { out.set("Content-Range", `bytes */${size}`); out.delete("Content-Length"); return new Response(null, { status: 416, headers: out }); }
    out.set("Content-Range", `bytes ${start}-${end}/${size}`); out.set("Content-Length", String(end - start + 1)); out.delete("ETag");
    return new Response(buf.slice(start, end + 1), { status: 206, headers: out });
  }
};
