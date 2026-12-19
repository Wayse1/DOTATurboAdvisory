"""Item icons from Valve's CDN with a local on-disk cache.

Icons are the 88x64 PNGs served by the Dota 2 ``dota_react`` image CDN.  They
are fetched on demand the first time an item is displayed and stored under
``assets/items`` so later runs work offline.  Standard library only.
"""

from __future__ import annotations

import os
import sys
import threading
import urllib.error
import urllib.request
from pathlib import Path

CDN_URL = ("https://cdn.cloudflare.steamstatic.com/apps/dota2/images/"
           "dota_react/items/{key}.png")
APP_NAME = "DotaTurboAdvisor"


def _default_dirs():
    """Return ``(bundled icons, writable cache)`` for source and frozen runs."""
    if getattr(sys, "frozen", False):
        bundle_root = Path(getattr(sys, "_MEIPASS",
                                   Path(sys.executable).parent))
        bundled = bundle_root / "assets" / "items"
        local_appdata = Path(os.environ.get("LOCALAPPDATA", str(Path.home())))
        return bundled, local_appdata / APP_NAME / "items"
    source = Path(__file__).resolve().parent.parent / "assets" / "items"
    return source, source


BUNDLED_DIR, CACHE_DIR = _default_dirs()
TIMEOUT = 8.0
_PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
_HEADERS = {
    "User-Agent": "DotaTurboAdvisor/1.1 (local desktop helper; item icons)",
    "Accept": "image/png",
}

# Display name -> CDN file key.  Some items keep legacy internal names
# (verified against the CDN: daedalus -> greater_crit, gleipnir -> gungir).
ICON_KEYS = {
    "Power Treads": "power_treads",
    "Phase Boots": "phase_boots",
    "Arcane Boots": "arcane_boots",
    "Tranquil Boots": "tranquil_boots",
    "Boots of Travel": "travel_boots",
    "Guardian Greaves": "guardian_greaves",
    "Magic Wand": "magic_wand",
    "Soul Ring": "soul_ring",
    "Hand of Midas": "hand_of_midas",
    "Helm of the Dominator": "helm_of_the_dominator",
    "Echo Sabre": "echo_sabre",
    "Armlet of Mordiggian": "armlet",
    "Mask of Madness": "mask_of_madness",
    "Vanguard": "vanguard",
    "Crimson Guard": "crimson_guard",
    "Blade Mail": "blade_mail",
    "Blink Dagger": "blink",
    "Force Staff": "force_staff",
    "Hurricane Pike": "hurricane_pike",
    "Eul's Scepter": "cyclone",
    "Lotus Orb": "lotus_orb",
    "Linken's Sphere": "sphere",
    "Aeon Disk": "aeon_disk",
    "Black King Bar": "black_king_bar",
    "Pipe of Insight": "pipe",
    "Eternal Shroud": "eternal_shroud",
    "Mage Slayer": "mage_slayer",
    "Glimmer Cape": "glimmer_cape",
    "Ghost Scepter": "ghost",
    "Ethereal Blade": "ethereal_blade",
    "Shiva's Guard": "shivas_guard",
    "Assault Cuirass": "assault",
    "Heart of Tarrasque": "heart",
    "Satanic": "satanic",
    "Butterfly": "butterfly",
    "Eye of Skadi": "skadi",
    "Spirit Vessel": "spirit_vessel",
    "Desolator": "desolator",
    "Solar Crest": "solar_crest",
    "Monkey King Bar": "monkey_king_bar",
    "Silver Edge": "silver_edge",
    "Daedalus": "greater_crit",
    "Bloodthorn": "bloodthorn",
    "Orchid Malevolence": "orchid",
    "Nullifier": "nullifier",
    "Scythe of Vyse": "sheepstick",
    "Rod of Atos": "rod_of_atos",
    "Gleipnir": "gungir",
    "Diffusal Blade": "diffusal_blade",
    "Abyssal Blade": "abyssal_blade",
    "Skull Basher": "basher",
    "Mjollnir": "mjollnir",
    "Maelstrom": "maelstrom",
    "Radiance": "radiance",
    "Battle Fury": "bfury",
    "Heaven's Halberd": "heavens_halberd",
    "Sange and Yasha": "sange_and_yasha",
    "Kaya and Sange": "kaya_and_sange",
    "Sange": "sange",
    "Yasha and Kaya": "yasha_and_kaya",
    "Manta Style": "manta",
    "Yasha": "yasha",
    "Kaya": "kaya",
    "Bloodstone": "bloodstone",
    "Aghanim's Scepter": "ultimate_scepter",
    "Refresher Orb": "refresher",
    "Octarine Core": "octarine_core",
    "Aether Lens": "aether_lens",
    "Gem of True Sight": "gem",
}

_inflight = set()
_lock = threading.Lock()


def icon_key(name):
    return ICON_KEYS.get(name)


def icon_path(name):
    """Local cache path for an item's icon (``None`` for unknown items)."""
    key = ICON_KEYS.get(name)
    return CACHE_DIR / f"{key}.png" if key else None


def bundled_icon(name):
    """Read-only icon shipped with an executable (``None`` for unknown items)."""
    key = ICON_KEYS.get(name)
    return BUNDLED_DIR / f"{key}.png" if key else None


def fetch_icon(name, timeout=TIMEOUT):
    """Return a cached/bundled icon path, downloading it once if needed.

    Returns ``None`` when the item is unknown, the download fails or the file
    does not look like a PNG (keeps error pages out of the cache).
    """
    path = icon_path(name)
    if path is None:
        return None
    if path.is_file() and path.stat().st_size > 0:
        return path
    bundled = bundled_icon(name)
    if bundled is not None and bundled.is_file() and bundled.stat().st_size > 0:
        return bundled
    request = urllib.request.Request(
        CDN_URL.format(key=ICON_KEYS[name]), headers=_HEADERS)
    try:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(request, timeout=timeout) as response:
            if getattr(response, "status", 200) != 200:
                return None
            data = response.read()
        if not data.startswith(_PNG_MAGIC):
            return None
        temporary = path.with_suffix(".part")
        temporary.write_bytes(data)
        os.replace(temporary, path)
        return path
    except (OSError, urllib.error.URLError):
        return None


def fetch_async(name, progress=None):
    """Download one icon in a daemon thread (no duplicate work in flight)."""
    if name not in ICON_KEYS:
        return None
    path = icon_path(name)
    if path is not None and path.is_file():
        if progress:
            progress(name, path)
        return None
    with _lock:
        if name in _inflight:
            return None
        _inflight.add(name)

    def worker():
        try:
            result = fetch_icon(name)
        finally:
            with _lock:
                _inflight.discard(name)
        if progress:
            progress(name, result)

    thread = threading.Thread(target=worker, name=f"icon-{name}", daemon=True)
    thread.start()
    return thread


def fetch_all(names=None, progress=None, timeout=TIMEOUT):
    """Download several icons sequentially; returns ``(ok, total)``."""
    items = sorted(ICON_KEYS) if names is None else list(names)
    ok = 0
    for name in items:
        path = fetch_icon(name, timeout=timeout)
        ok += 1 if path is not None else 0
        if progress:
            progress(name, path)
    return ok, len(items)


def app_icon_path():
    """Window/exe icon shipped with the app (``None`` if missing)."""
    if getattr(sys, "frozen", False):
        base = Path(getattr(sys, "_MEIPASS",
                            Path(sys.executable).parent)) / "assets"
    else:
        base = Path(__file__).resolve().parent.parent / "assets"
    path = base / "app.ico"
    return path if path.is_file() else None


def load_photo(master, name):
    """Return a ``tkinter.PhotoImage`` for an icon (cache first, then bundled)."""
    if master is None:
        return None
    path = icon_path(name)
    if path is None or not path.is_file():
        path = bundled_icon(name)
    if path is None or not path.is_file() or path.stat().st_size == 0:
        return None
    try:
        import tkinter as tk
        return tk.PhotoImage(master=master, file=str(path))
    except Exception:  # noqa: BLE001 - Tk raises TclError for bad images
        return None
