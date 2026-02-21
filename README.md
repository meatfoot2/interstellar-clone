# Interstellar Proxy UI

## Run locally

Project folder path in this environment:

```bash
/workspace/interstellar-clone
```

If you're not already in that folder, run:

```bash
cd /workspace/interstellar-clone
```

Then start the app:

```bash
node server.js
```

Open:

- `http://localhost:4173`

Then use the URL box or click a game card and press **Launch**.

### One-copy command (from any folder)

```bash
cd /workspace/interstellar-clone && node server.js
```

## What is implemented

- Static UI hosting (`index.html`, `styles.css`, `script.js`)
- Proxy endpoint: `/service/<base64-url>`
- Basic HTML link rewriting so subsequent links stay under `/service/*`
- Game library with real Poki/CrazyGames links

## Notes

- Some hosts block embedding in iframes (`Open about:blank mode`), so use **Launch** for better compatibility.
- Some game platforms may still block proxied traffic depending on CSP, anti-bot, and origin checks.
