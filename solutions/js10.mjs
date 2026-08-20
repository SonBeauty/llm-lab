// Lời giải mẫu js10 — Router kiểu React Router.

export function parseQuery(qs) {
  const out = {};
  if (!qs) return out;
  for (const pair of qs.split("&")) {
    if (!pair) continue;
    const eq = pair.indexOf("=");
    const rawKey = eq === -1 ? pair : pair.slice(0, eq);
    const rawValue = eq === -1 ? "" : pair.slice(eq + 1);
    out[decodeURIComponent(rawKey)] = decodeURIComponent(rawValue);
  }
  return out;
}

const segments = (path) => path.split("/").filter(Boolean);

function matchPath(pattern, urlPath) {
  const pat = segments(pattern);
  const url = segments(urlPath);
  const params = {};

  for (let i = 0; i < pat.length; i++) {
    if (pat[i] === "*") {
      params.wild = url.slice(i).join("/");
      return params;                     // "*" nuốt hết phần còn lại
    }
    if (i >= url.length) return null;
    if (pat[i].startsWith(":")) params[pat[i].slice(1)] = url[i];
    else if (pat[i] !== url[i]) return null;
  }
  return pat.length === url.length ? params : null;
}

export function createRouter(routes) {
  return {
    match(url) {
      const q = url.indexOf("?");
      const path = q === -1 ? url : url.slice(0, q);
      const query = parseQuery(q === -1 ? "" : url.slice(q + 1));

      for (const route of routes) {      // route khai báo trước được ưu tiên
        const params = matchPath(route.path, path);
        if (params) return { handler: route.handler, params, query };
      }
      return null;
    },
  };
}
