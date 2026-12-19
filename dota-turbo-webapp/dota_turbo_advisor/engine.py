"""Recommendation engine: Turbo core build + enemy-driven counter items.

The hero's curated Turbo core is the baseline.  The first three non-boots core
items are locked in (they define the hero's plan), the boots are locked in, and
the remaining two slots are scored against the enemy lineup:

    score = core_priority + 0.5 * matched_threat_weight + turbo_bonus

``matched_threat_weight`` sums, over every answered threat tag, the tag's total
weight (sum of the enemy heroes' weights) times the item's counter strength.
"""

from __future__ import annotations

from dataclasses import dataclass

from .items import ITEM_LIST, ITEMS
from .rules import STARTING_ITEMS, THREAT_ORDER, TURBO_NOTES

CORE_BASE = (4.2, 3.6, 3.0, 2.4, 1.8)  # per non-boots core slot, in order
ANCHORS = 3                            # core items that are never swapped
SLOTS = 6
COUNTER_SCALE = 0.9
COUNTER_CAP = 10.0
ANTI_HEAL = ("Spirit Vessel", "Eye of Skadi", "Shiva's Guard")
TRUE_STRIKE = ("Monkey King Bar", "Silver Edge", "Bloodthorn")
MAGIC_DEFENSE = ("Black King Bar", "Linken's Sphere", "Aeon Disk",
                 "Pipe of Insight", "Eternal Shroud", "Mage Slayer")


@dataclass(frozen=True)
class Pick:
    item: object
    score: float
    matched: tuple
    core: bool

    @property
    def name(self):
        return self.item.name

    @property
    def cost(self):
        return self.item.cost


@dataclass(frozen=True)
class ThreatInfo:
    tag: str
    heroes: tuple
    weight: int


@dataclass(frozen=True)
class Recommendation:
    hero: object
    enemies: tuple
    threats: tuple        # ThreatInfo, strongest first
    build: tuple          # 6 Picks (boots first)
    situational: tuple    # next best options / swapped-out core items
    uncovered: tuple      # ThreatInfo with no answer in the build
    notes: tuple          # advice lines

    @property
    def total_cost(self):
        return sum(pick.cost for pick in self.build)


def _boots_item(hero):
    for name in hero.core:
        if "boots" in ITEMS[name].groups:
            return ITEMS[name]
    return ITEMS["Power Treads"]


def _core_others(hero):
    return [ITEMS[name] for name in hero.core if "boots" not in ITEMS[name].groups]


def _threat_table(enemies):
    table = {}
    for hero in enemies:
        for tag, weight in hero.threats.items():
            entry = table.setdefault(tag, {"heroes": [], "weight": 0})
            entry["heroes"].append(hero)
            entry["weight"] += weight
    return {
        tag: ThreatInfo(tag, tuple(sorted(data["heroes"],
                                          key=lambda h: h.name)),
                        data["weight"])
        for tag, data in table.items()
    }


def _counter_score(item, weights):
    raw = 0.0
    matched = []
    for tag, strength in item.counters:
        if tag in weights:
            raw += weights[tag] * strength
            matched.append(tag)
    matched.sort(key=lambda tag: THREAT_ORDER.get(tag, 999))
    return min(raw, COUNTER_CAP), tuple(matched)


def _style_ok(item, hero):
    return not item.styles or hero.style in item.styles


def _sort_threats(threats):
    return tuple(sorted(threats.values(),
                        key=lambda info: (-info.weight,
                                          THREAT_ORDER.get(info.tag, 999))))


def _build_order(core_others):
    """Core picks stay in their guide order; counter pickups follow by score."""
    core_rank = {item.name: index for index, item in enumerate(core_others)}

    def key(pick):
        if pick.core:
            return (0, core_rank.get(pick.name, 99), -pick.score, pick.name)
        return (1, 0, -pick.score, pick.name)

    return key


def recommend(hero, enemies):
    """Return a Recommendation for ``hero`` against ``enemies``."""
    seen, unique = set(), []
    for enemy in enemies:
        if enemy.key != hero.key and enemy.key not in seen:
            seen.add(enemy.key)
            unique.append(enemy)
    enemies = tuple(unique)

    threats = _threat_table(enemies)
    weights = {tag: info.weight for tag, info in threats.items()}
    boots = _boots_item(hero)
    core_others = _core_others(hero)
    core_names = {item.name for item in core_others}

    chosen = []
    used_groups = set(boots.groups)
    answered = {}  # threat tag -> number of picks that already answer it

    def score(item, base, core):
        raw = 0.0
        matched = []
        for tag, strength in item.counters:
            if tag in weights:
                raw += weights[tag] * strength * (0.5 ** answered.get(tag, 0))
                matched.append(tag)
        matched.sort(key=lambda tag: THREAT_ORDER.get(tag, 999))
        return Pick(item, base + COUNTER_SCALE * min(raw, COUNTER_CAP)
                    + item.turbo, tuple(matched), core)

    def plain(item, base, core):
        raw, matched = _counter_score(item, weights)
        return Pick(item, base + COUNTER_SCALE * raw + item.turbo, matched, core)

    def add(pick):
        if any(p.item.name == pick.item.name for p in chosen):
            return False
        groups = set(pick.item.groups)
        if groups & used_groups:
            return False
        chosen.append(pick)
        used_groups.update(groups)
        for tag in pick.matched:
            answered[tag] = answered.get(tag, 0) + 1
        return True

    # Locked anchors: the hero's first three non-boots core items.
    for index, item in enumerate(core_others[:ANCHORS]):
        add(score(item, CORE_BASE[min(index, len(CORE_BASE) - 1)], True))

    candidates = []
    for index, item in enumerate(core_others[ANCHORS:], start=ANCHORS):
        candidates.append((item, CORE_BASE[min(index, len(CORE_BASE) - 1)],
                           True))
    for item in ITEM_LIST:
        if not item.slot or item.name in core_names or "boots" in item.groups:
            continue
        if not _style_ok(item, hero):
            continue
        candidates.append((item, 0.0, False))

    while len(chosen) < SLOTS - 1:
        best = None
        for item, base, core in candidates:
            if any(pick.item.name == item.name for pick in chosen):
                continue
            if set(item.groups) & used_groups:
                continue
            pick = score(item, base, core)
            if not pick.matched and not core:
                continue
            key = (pick.score, 1 if core else 0, -item.cost, item.name)
            if best is None or key > best[0]:
                best = (key, pick)
        if best is None:
            break
        add(best[1])

    build = (plain(boots, 0.0, True),) + tuple(
        sorted(chosen, key=_build_order(core_others))
    )
    build_names = {pick.name for pick in build}

    situational = []
    for item in ITEM_LIST:
        if item.name in build_names or "boots" in item.groups:
            continue
        if not _style_ok(item, hero):
            continue
        pick = plain(item, 0.0, False)
        if pick.matched:
            situational.append(pick)
    for index, item in enumerate(core_others):
        if item.name in build_names:
            continue
        situational.append(plain(
            item, CORE_BASE[min(index, len(CORE_BASE) - 1)], True))
    situational.sort(key=lambda pick: (-pick.score, pick.name))

    covered = set(answered)
    covered.update(tag for tag, _strength in boots.counters if tag in weights)
    uncovered = tuple(info for info in _sort_threats(threats)
                      if info.tag not in covered)


    return Recommendation(
        hero=hero,
        enemies=enemies,
        threats=_sort_threats(threats),
        build=build,
        situational=tuple(situational[:4]),
        uncovered=uncovered,
        notes=_notes(hero, threats, build),
    )


def _names(threats, tag):
    info = threats.get(tag)
    if not info:
        return ""
    return ", ".join(hero.name for hero in info.heroes)


def _notes(hero, threats, build):
    names = {pick.name for pick in build}
    notes = [f"Start: {STARTING_ITEMS.get(hero.style, STARTING_ITEMS['carry'])}"]
    notes.extend(TURBO_NOTES[:2])

    if "invisibility" in threats:
        notes.append(
            "Detection vs " + _names(threats, "invisibility") +
            ": carry Dust of Appearance + Sentry Wards every fight; a Gem of "
            "True Sight is worth it once you are ahead."
        )
    healing = threats.get("healing")
    if healing and healing.weight >= 4 and not names.intersection(ANTI_HEAL):
        notes.append("No anti-heal in the six items - consider Spirit Vessel / "
                     "Eye of Skadi / Shiva's Guard.")
    evasion = threats.get("evasion")
    if evasion and not names.intersection(TRUE_STRIKE):
        notes.append("Evasion unanswered - the damage dealer needs Monkey King "
                     "Bar (or Silver Edge vs passives).")
    magic = 0
    for tag in ("magic_burst", "lockdown"):
        if tag in threats:
            magic += threats[tag].weight
    if magic >= 8 and not names.intersection(MAGIC_DEFENSE):
        notes.append("Heavy magic/lockdown and no BKB-style item in the build.")
    notes.append("Anything under NOT COVERED is a threat this build ignores - "
                 "swap the weakest slot for its suggested answer.")
    return tuple(notes)
