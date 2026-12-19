"""Structured rendering shared by the CLI and the Tkinter GUI."""

from dataclasses import dataclass

from .rules import THREATS

RULE = "=" * 64
SUB = "-" * 64


def _gold(value):
    return f"{value:,}"


def _threat_map(rec):
    return {info.tag: info for info in rec.threats}


def _matched_text(pick, rec):
    if not pick.matched:
        return "flex slot"
    lookup = _threat_map(rec)
    pieces = []
    for tag in pick.matched:
        label = THREATS.get(tag, (tag, ""))[0]
        info = lookup.get(tag)
        names = ", ".join(hero.name for hero in info.heroes) if info else ""
        pieces.append(f"{label} ({names})" if names else label)
    return "; ".join(pieces)


def _reason(pick, rec):
    if "boots" in pick.item.groups:
        if pick.name == "Boots of Travel":
            return ("Boots of Travel - Turbo map control and split-push for "
                    "this hero.")
        return ("Boots for this hero - upgrade to Boots of Travel once you are "
                "6-slotted.")
    if pick.matched and pick.core:
        return "Core pick; answers " + _matched_text(pick, rec)
    if pick.matched:
        return "Counters " + _matched_text(pick, rec)
    return "Standard Turbo core for this hero."


@dataclass(frozen=True)
class Block:
    kind: str
    text: str
    pick: object = None


def pick_tags(pick):
    tags = []
    if "boots" in pick.item.groups:
        tags.append("boots")
    elif pick.core:
        tags.append("core")
    if pick.matched:
        tags.append("counter")
    return tags


def pick_reason(pick, rec):
    """Public wrapper for the per-item explanation (used by GUI cards)."""
    return _reason(pick, rec)


def build_blocks(rec):
    """Break the recommendation into typed blocks for the GUI and the CLI."""
    blocks = [Block("title", "DOTA 2 TURBO ITEM ADVISOR"), Block("rule", RULE)]
    blocks.append(Block("hero", f"Hero    : {rec.hero.name}  [{rec.hero.style}]"))
    if rec.enemies:
        blocks.append(Block("enemies", "Enemies : " + ", ".join(
            hero.name for hero in rec.enemies)))
    else:
        blocks.append(Block(
            "enemies", "Enemies : (none) - showing the plain Turbo core build"))
    blocks.append(Block("blank", ""))

    blocks.append(Block("heading", "ENEMY THREATS"))
    if rec.threats:
        for info in rec.threats[:8]:
            label, advice = THREATS.get(info.tag, (info.tag, ""))
            names = ", ".join(hero.name for hero in info.heroes)
            blocks.append(Block(
                "threat", f"  {label} (weight {info.weight}) - {names}"))
            blocks.append(Block("advice", f"      -> {advice}"))
    else:
        blocks.append(Block("text", "  No enemy threats detected."))
    blocks.append(Block("blank", ""))

    blocks.append(Block(
        "heading",
        f"RECOMMENDED 6 ITEMS  (approx {_gold(rec.total_cost)} gold)"))
    for index, pick in enumerate(rec.build, start=1):
        tag_text = f"   [{' | '.join(pick_tags(pick))}]" if pick_tags(pick) else ""
        blocks.append(Block(
            "item",
            f"  {index}. {pick.name}  (~{_gold(pick.cost)}g){tag_text}",
            pick=pick,
        ))
        blocks.append(Block("detail", "     " + pick_reason(pick, rec)))
    blocks.append(Block("blank", ""))

    blocks.append(Block("heading", "SITUATIONAL SWAPS"))
    if rec.situational:
        for pick in rec.situational:
            blocks.append(Block(
                "situational",
                f"  - {pick.name} (~{_gold(pick.cost)}g): "
                + _matched_text(pick, rec),
                pick=pick,
            ))
    else:
        blocks.append(Block(
            "text", "  - No better alternatives for this lineup."))
    blocks.append(Block("blank", ""))

    if rec.uncovered:
        blocks.append(Block("heading", "NOT COVERED BY THE BUILD"))
        for info in rec.uncovered[:5]:
            label, advice = THREATS.get(info.tag, (info.tag, ""))
            names = ", ".join(hero.name for hero in info.heroes)
            blocks.append(Block(
                "uncovered", f"  - {label} ({names}) -> {advice}"))
        blocks.append(Block("blank", ""))

    blocks.append(Block("heading", "NOTES"))
    for note in rec.notes:
        blocks.append(Block("note", f"  * {note}"))
    return blocks


def format_recommendation(rec):
    """Return the full recommendation as a printable string."""
    return "\n".join(block.text for block in build_blocks(rec))
