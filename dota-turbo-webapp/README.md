# DOTA 2 Turbo Item Advisor — Web

Web version of the desktop app: pick your hero and the enemy lineup, get the
six items to build in Turbo mode, with counter-picks, situational swaps and
notes.

- **Backend**: Flask + the same recommendation engine as the desktop app
  (`dota_turbo_advisor/engine.py` — 124 heroes, 69 items, 22 threat types).
- **Frontend**: plain HTML/CSS/JS, dark mode by default (toggle in the header),
  8px spacing grid, responsive card layout.
- **Icons**: bundled in `static/icons/` (from Valve's Dota 2 CDN).

## Project layout

```
app.py                  Flask app + JSON API
dota_turbo_advisor/     engine + data (no Tkinter)
static/css/styles.css   design tokens + layout
static/js/app.js        UI logic
static/icons/*.png      item icons (69 files)
templates/index.html    page shell
requirements.txt        flask, gunicorn
Procfile                Railway / Heroku start command
render.yaml             Render blueprint (free tier)
Dockerfile              for Fly.io / any container host
```

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open <http://127.0.0.1:5000>. (`gunicorn` only runs on Linux servers; on
Windows use `python app.py` — the start command in Procfile/render.yaml is
for the hosted environment.)

## API

- `GET /api/heroes` → `{"heroes": ["Abaddon", ...]}`
- `GET /api/recommend?hero=pa&enemies=axe,lion` → JSON with the six-item
  build (`name`, `cost`, `tags`, `reason`, `icon`), situational swaps,
  uncovered threats and notes. Unknown heroes return `400` with an `error`
  message. Hero names accept keys/aliases (`pa`, `qop`, `am`, ...).

## Deploy from GitHub

1. Create a new repository on GitHub (e.g. `dota-turbo-webapp`) and push this
   folder:

   ```powershell
   git init
   git add .
   git commit -m "Dota Turbo web advisor"
   git branch -M main
   git remote add origin https://github.com/<you>/dota-turbo-webapp.git
   git push -u origin main
   ```

2. Pick a host (all free tiers work):

   **Render** (recommended, blueprint included):
   - <https://dashboard.render.com> → **New** → **Blueprint** → select the
     repo. `render.yaml` sets build/start commands automatically.
   - Manual alternative: **New → Web Service** with
     build `pip install -r requirements.txt` and start
     `gunicorn app:app --bind 0.0.0.0:$PORT`.

   **Railway**:
   - <https://railway.app> → **New Project → Deploy from GitHub repo**.
     Nixpacks detects Python and uses the `Procfile`.

   **Fly.io** (Docker included):
   - `fly launch` in this folder, then `fly deploy`.

   **PythonAnywhere**: manual WSGI setup — point it at `app.py` and use
   `app` as the WSGI callable (no gunicorn needed there).

   Free tiers sleep when idle, so the first request after a pause can take
   ~30–60 s to wake the app.

3. Visit the URL the host gives you (e.g.
   `https://dota-turbo-advisor.onrender.com`).

## Notes

- Item icons/images belong to Valve; this is an unofficial helper app.
- Updating hero/item data: edit `dota_turbo_advisor/heroes.py`,
  `items.py` or `rules.py` and redeploy — the engine picks changes up on
  restart. The desktop repo also has `export_data.py` for a JSON snapshot.
