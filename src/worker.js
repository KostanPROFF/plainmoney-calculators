// Serves the static site from public/, redirects www to the bare domain, and one small endpoint: /api/geo reports the visitor's
// country and US state from Cloudflare's IP geolocation, so calculators can preselect a state.
const CANONICAL_ORIGIN = "https://plainmoneycalc.com";
const CANONICAL_HOST = "plainmoneycalc.com";
const WWW_HOST = "www.plainmoneycalc.com";

// The asset server answers the non-canonical shapes of a URL (/about/, /about.html, /es) with a temporary
// 307 pointing at the one URL we want indexed. That target never changes, so a crawler should treat it as
// moved for good instead of as a detour: rewrite the temporary redirect to a permanent one, keeping the
// location the asset server chose. Only same-site locations are rewritten, so a redirect that leaves the
// site stays temporary.
function permanent(res) {
  const location = res.status === 307 ? res.headers.get("location") : null;
  if (!location || !location.startsWith("/") || location.startsWith("//")) return res;
  return new Response(null, { status: 301, headers: { location } });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    // The local preview server runs on http and hands the worker the domain from the routes, so a preview
    // request looks exactly like a plain http request to the live site. That header only ever appears in
    // the preview, so it tells the two apart and keeps the preview working over http.
    const preview = request.headers.has("mf-original-hostname");
    // One host for search engines: www.plainmoneycalc.com used to serve the same pages as the bare domain,
    // so Google crawled both copies. Send it to the bare domain with a permanent redirect.
    // The target is built from a fixed origin, never from the request's Host header, so the redirect can only
    // ever point at our own site. Leading slashes are collapsed so a path like "//evil.com" stays a path.
    if (url.hostname === WWW_HOST) {
      const path = url.pathname.replace(/^\/+/, "/");
      return Response.redirect(CANONICAL_ORIGIN + path + url.search, 301);
    }
    // http:// answered with the page itself, so the same content lived under two schemes and the plain
    // http copy looked like the original to a crawler. Send every plain http request to https.
    if (!preview && url.protocol === "http:" && url.hostname === CANONICAL_HOST) {
      const path = url.pathname.replace(/^\/+/, "/");
      return Response.redirect(CANONICAL_ORIGIN + path + url.search, 301);
    }
    if (url.pathname === "/api/geo") {
      const cf = request.cf || {};
      return Response.json(
        { country: cf.country || null, region: cf.country === "US" ? cf.regionCode || null : null },
        { headers: { "cache-control": "private, no-store" } },
      );
    }
    // /.well-known/ai.txt is a static file too; this only answers if a deploy ever leaves the dot folder out.
    // Chrome fetches this to trust the Google Play app (android/); it must answer 200 with no redirect.
    if (url.pathname === "/.well-known/assetlinks.json") {
      const res = await env.ASSETS.fetch(new Request(new URL("/assetlinks.json", url), request));
      return new Response(res.body, { status: res.status, headers: { "content-type": "application/json", "access-control-allow-origin": "*" } });
    }
    if (url.pathname === "/.well-known/ai.txt") {
      return permanent(await env.ASSETS.fetch(new Request(new URL("/ai.txt", url), request)));
    }
    return permanent(await env.ASSETS.fetch(request));
  },
};
