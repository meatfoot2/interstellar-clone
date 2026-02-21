\# Interstellar Proxy UI



\## Run locally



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

python3 server.py

```



Open:



\- `http://localhost:4173`



Then use the URL box or click a game card and press \*\*Launch\*\*.



\### One-copy command (from any folder)



```bash

cd /workspace/interstellar-clone \&\& python3 server.py

```



\## What is implemented



\- Static UI hosting (`index.html`, `styles.css`, `script.py`)

\- Proxy endpoint: `/service/<base64-url>`

\- Basic HTML link rewriting so subsequent links stay under `/service/\*`

\- Game library with real Poki/CrazyGames links



\## Notes



\- Some hosts block embedding in iframes (`Open about:blank mode`), so use \*\*Launch\*\* for better compatibility.

\- Some game platforms may still block proxied traffic depending on CSP, anti-bot, and origin checks.



\## Put this on GitHub (so you can download it anywhere)



From `/workspace/interstellar-clone`, run:



```bash

git init

git add .

git commit -m "Initial interstellar proxy site"

```



Create a new empty GitHub repo, then connect and push:



```bash

git branch -M main

git remote add origin https://github.com/<your-username>/<your-repo>.git

git push -u origin main

```



After that, you can get all files by either:



\- Clicking \*\*Code → Download ZIP\*\* on GitHub, or

\- Cloning:



```bash

git clone https://github.com/<your-username>/<your-repo>.git

```

