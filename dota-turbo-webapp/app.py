"""Flask web UI for the Dota 2 Turbo Item Advisor.

Run locally:
    python app.py            (http://127.0.0.1:5000)

Production (Render/Railway/Fly):
    gunicorn app:app         (see Procfile / render.yaml / Dockerfile)
"""

from __future__ import annotations

from flask import Flask, jsonify, render_template, request

from dota_turbo_advisor import icons
from dota_turbo_advisor.engine import recommend
from dota_turbo_advisor.heroes import HERO_LIST, resolve_hero
from dota_turbo_advisor.render import _matched_text, pick_reason, pick_tags
from dota_turbo_advisor.rules import THREATS

app = Flask(__name__)
HERO_NAMES = sorted(hero.name for hero in HERO_LIST)


def _icon_key(name):
    return icons.ICON_KEYS.get(name)


def _error_message(exc):
    """KeyError strings come wrapped in quotes - strip them for display."""
    text = str(exc)
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "'\"":
        text = text[1:-1]
    return text


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/heroes")
def api_heroes():
    return jsonify({"heroes": HERO_NAMES})


@app.get("/api/recommend")
def api_recommend():
    hero_text = (request.args.get("hero") or "").strip()
    enemies_text = request.args.get("enemies") or ""
    try:
        hero = resolve_hero(hero_text)
        enemies = [resolve_hero(part)
                   for part in enemies_text.split(",") if part.strip()]
    except KeyError as exc:
        return jsonify({"error": _error_message(exc)}), 400

    rec = recommend(hero, enemies)
    return jsonify({
        "hero": {"name": rec.hero.name, "style": rec.hero.style},
        "enemies": [enemy.name for enemy in rec.enemies],
        "total_gold": rec.total_cost,
        "build": [
            {
                "name": pick.name,
                "cost": pick.cost,
                "tags": pick_tags(pick),
                "reason": pick_reason(pick, rec),
                "icon": _icon_key(pick.name),
            }
            for pick in rec.build
        ],
        "situational": [
            {
                "name": pick.name,
                "cost": pick.cost,
                "icon": _icon_key(pick.name),
                "matched": _matched_text(pick, rec),
            }
            for pick in rec.situational
        ],
        "uncovered": [
            {
                "label": THREATS.get(info.tag, (info.tag, ""))[0],
                "heroes": ", ".join(hero_.name for hero_ in info.heroes),
                "advice": THREATS.get(info.tag, (info.tag, ""))[1],
            }
            for info in rec.uncovered[:5]
        ],
        "notes": list(rec.notes),
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
