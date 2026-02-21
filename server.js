const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = process.env.PORT || 4173;
const ROOT = __dirname;

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.ico': 'image/x-icon',
};

function send(res, status, body, headers = {}) {
  res.writeHead(status, {
    'Cache-Control': 'no-store',
    ...headers,
  });
  res.end(body);
}

function toProxyPath(rawURL) {
  return `/service/${Buffer.from(rawURL).toString('base64')}`;
}

function rewriteHTML(html, baseURL) {
  return html.replace(/\b(href|src|action)=(["'])(.*?)\2/gi, (full, attr, quote, value) => {
    const trimmed = value.trim();
    if (!trimmed || trimmed.startsWith('#') || trimmed.startsWith('data:') || trimmed.startsWith('javascript:')) {
      return full;
    }

    try {
      const absolute = new URL(trimmed, baseURL).toString();
      return `${attr}=${quote}${toProxyPath(absolute)}${quote}`;
    } catch {
      return full;
    }
  });
}

async function handleProxy(req, res) {
  const encoded = decodeURIComponent(req.url.slice('/service/'.length));
  let target;

  try {
    target = Buffer.from(encoded, 'base64').toString('utf8');
    new URL(target);
  } catch {
    send(res, 400, 'Invalid proxy URL');
    return;
  }

  try {
    const upstream = await fetch(target, {
      redirect: 'follow',
      headers: {
        'User-Agent': 'InterstellarProxy/1.0',
      },
    });

    const contentType = upstream.headers.get('content-type') || 'application/octet-stream';
    const status = upstream.status;

    if (contentType.includes('text/html')) {
      const html = await upstream.text();
      const rewritten = rewriteHTML(html, upstream.url);
      send(res, status, rewritten, {
        'Content-Type': 'text/html; charset=utf-8',
        'X-Proxy-Target': upstream.url,
      });
      return;
    }

    const buffer = Buffer.from(await upstream.arrayBuffer());
    send(res, status, buffer, {
      'Content-Type': contentType,
      'X-Proxy-Target': upstream.url,
    });
  } catch (error) {
    send(res, 502, `Proxy fetch failed: ${error.message}`);
  }
}

function handleStatic(req, res) {
  const route = req.url === '/' ? '/index.html' : req.url;
  const safePath = path.normalize(route).replace(/^\.\.(\/|\\|$)/, '');
  const filePath = path.join(ROOT, safePath);

  if (!filePath.startsWith(ROOT)) {
    send(res, 403, 'Forbidden');
    return;
  }

  fs.readFile(filePath, (err, data) => {
    if (err) {
      send(res, 404, 'Not found');
      return;
    }
    const ext = path.extname(filePath);
    send(res, 200, data, { 'Content-Type': MIME_TYPES[ext] || 'application/octet-stream' });
  });
}

const server = http.createServer(async (req, res) => {
  if (!req.url) {
    send(res, 400, 'Bad request');
    return;
  }

  if (req.url.startsWith('/service/')) {
    await handleProxy(req, res);
    return;
  }

  handleStatic(req, res);
});

server.listen(PORT, () => {
  console.log(`Interstellar proxy server running at http://localhost:${PORT}`);
});
