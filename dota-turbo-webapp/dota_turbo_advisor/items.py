"""Item catalogue for the Turbo item advisor.

Every item lists the *threat tags* it answers (see ``rules.py``) together with
a strength between 0 and 1.  The engine multiplies the enemy threat weight by
that strength, so a dedicated counter (MKB vs evasion = 1.0) outranks a weak
side benefit (Sange vs silence = 0.3).

``groups`` marks mutually exclusive upgrade families: a six-slot build can hold
at most one item per group (one pair of boots, Maelstrom *or* Mjollnir, one
Sange-based item, one Yasha-based item, one Kaya-based item, ...).

Costs are approximate (patch ~7.39) and only used for display.
"""

from dataclasses import dataclass

_ANY = frozenset()
_CARRY = frozenset({"carry"})
_CARRY_GANKER = frozenset({"carry", "ganker"})
_CARRY_TANK = frozenset({"carry", "tank"})
_TANK_INIT = frozenset({"tank", "initiator"})
_CASTER = frozenset({"caster"})
_SUPPORT_CASTER = frozenset({"support", "caster"})
_PHYS_CARRY = frozenset({"carry", "ganker", "tank"})
_CASTER_GANKER = frozenset({"caster", "ganker"})
_SUPPORT_TANK_INIT = frozenset({"support", "tank", "initiator"})


@dataclass(frozen=True)
class Item:
    name: str
    cost: int
    counters: tuple = ()      # tuple of (threat tag, strength)
    styles: frozenset = _ANY  # empty = usable by any hero style
    groups: tuple = ()        # mutually exclusive upgrade families
    turbo: float = 0.0        # extra score in Turbo mode
    slot: bool = True         # False = never auto-picked for a 6-slot build


def I(name, cost, counters=None, styles=_ANY, groups=(), turbo=0.0, slot=True):
    return Item(
        name=name,
        cost=cost,
        counters=tuple(counters.items()) if counters else (),
        styles=frozenset(styles),
        groups=tuple(groups),
        turbo=turbo,
        slot=slot,
    )


ITEM_LIST = [
    # ---------------------------------------------------------------- boots
    I("Power Treads", 1400, groups=("boots",), turbo=0.2),
    I("Phase Boots", 1500, groups=("boots",), turbo=0.3),
    I("Arcane Boots", 1400, groups=("boots",), turbo=0.2),
    I("Tranquil Boots", 925, groups=("boots",)),
    I("Boots of Travel", 2500, {"rat": 0.5}, groups=("boots",), turbo=0.4),
    I("Guardian Greaves", 4950, {"silence": 0.6, "dot": 0.5, "magic_burst": 0.3},
      _SUPPORT_TANK_INIT, ("boots",), turbo=0.1),

    # ------------------------------------------------------- cheap utility
    I("Magic Wand", 450, {"mana_drain": 0.5, "dot": 0.3}),
    I("Soul Ring", 780, {"mana_drain": 0.4}),
    I("Hand of Midas", 2200, turbo=-2.0),
    I("Helm of the Dominator", 2400, {"summons": 0.3}, _CARRY),
    I("Echo Sabre", 2700, styles=_CARRY_GANKER),
    I("Armlet of Mordiggian", 2500, styles=_CARRY_TANK),
    I("Mask of Madness", 1900, styles=_CARRY),
    I("Vanguard", 1700, {"physical_dps": 0.4, "illusions": 0.3}, _TANK_INIT,
      ("vanguard",)),
    I("Crimson Guard", 3650, {"physical_dps": 0.7, "illusions": 0.7,
                              "summons": 0.8}, _TANK_INIT, ("vanguard",)),
    I("Blade Mail", 2100, {"physical_dps": 0.5, "burst": 0.4},
      frozenset({"tank", "initiator", "ganker"})),

    # ------------------------------------------------------------- mobility
    I("Blink Dagger", 2250, {"poke": 0.6}),
    I("Force Staff", 2200, {"poke": 0.5}),
    I("Hurricane Pike", 4300, {"poke": 0.7}, frozenset({"carry", "caster"})),

    # ------------------------------------------------- defensive utility
    I("Eul's Scepter", 2750, {"silence": 0.8, "dot": 0.6}),
    I("Lotus Orb", 3850, {"targeted": 0.9, "silence": 0.7, "lockdown": 0.4}),
    I("Linken's Sphere", 4800, {"targeted": 1.0, "lockdown": 0.6, "burst": 0.6}),
    I("Aeon Disk", 3000, {"burst": 1.0, "lockdown": 0.6, "jump_in": 0.5,
                          "targeted": 0.4}),
    I("Black King Bar", 4050, {"magic_burst": 1.0, "lockdown": 0.9,
                               "silence": 1.0, "burst": 0.8, "dot": 0.6}),
    I("Pipe of Insight", 3475, {"magic_burst": 0.9, "dot": 0.7},
      frozenset({"tank", "initiator", "support"}), ("hood",)),
    I("Eternal Shroud", 3600, {"magic_burst": 0.9, "dot": 0.5},
      frozenset({"tank", "caster"}), ("hood",)),
    I("Mage Slayer", 4200, {"magic_burst": 0.8, "dot": 0.4}, _CARRY_GANKER),
    I("Glimmer Cape", 2000, {"magic_burst": 0.6, "burst": 0.5}),
    I("Ghost Scepter", 1500, {"physical_dps": 0.9, "burst": 0.5}, _SUPPORT_CASTER),
    I("Ethereal Blade", 4900, {"physical_dps": 0.7, "burst": 0.3},
      frozenset({"caster", "ganker"})),

    # ------------------------------------------------------------- tanking
    I("Shiva's Guard", 4850, {"physical_dps": 0.8},
      frozenset({"tank", "caster", "initiator"})),
    I("Assault Cuirass", 5100, {"physical_dps": 0.8, "armor_shred": 0.6},
      frozenset({"carry", "tank", "initiator"})),
    I("Heart of Tarrasque", 5000, {"burst": 0.5, "physical_dps": 0.3}, _CARRY_TANK),
    I("Satanic", 5300, {"burst": 0.4}, _CARRY),
    I("Butterfly", 5000, {"physical_dps": 0.9}, _CARRY),
    I("Eye of Skadi", 5300, {"healing": 0.8, "high_hp": 0.6, "escape": 0.4},
      _CARRY_TANK),
    I("Spirit Vessel", 2700, {"healing": 1.0, "high_hp": 0.5}),

    # -------------------------------------------------------- damage / shred
    I("Desolator", 3500, {"high_armor": 1.0}, _CARRY_GANKER),
    I("Solar Crest", 2700, {"high_armor": 0.8, "physical_dps": 0.5}),
    I("Monkey King Bar", 4700, {"evasion": 1.0}, _CARRY),
    I("Silver Edge", 5300, {"passive_reliant": 1.0, "evasion": 0.7}, _CARRY_GANKER),
    I("Daedalus", 5100, styles=_CARRY),
]

ITEM_LIST += [
    # --------------------------------------------------------------- control
    I("Bloodthorn", 6800, {"escape": 0.8, "burst": 0.4},
      frozenset({"carry", "ganker", "caster"}), ("orchid",)),
    I("Orchid Malevolence", 3275, {"escape": 0.7},
      frozenset({"carry", "ganker", "caster"}), ("orchid",)),
    I("Nullifier", 4400, {"save": 1.0, "escape": 0.7}, _CARRY_GANKER),
    I("Scythe of Vyse", 5700, {"escape": 1.0, "jump_in": 0.4}),
    I("Rod of Atos", 2500, {"escape": 0.8}),
    I("Gleipnir", 4550, {"escape": 0.8, "illusions": 0.5, "summons": 0.5}),
    I("Diffusal Blade", 2500, {"escape": 0.5}, _CARRY_GANKER),
    I("Abyssal Blade", 6400, {"escape": 0.9}, _PHYS_CARRY, ("basher",)),
    I("Skull Basher", 2875, {"escape": 0.6}, _PHYS_CARRY, ("basher",)),

    # ----------------------------------------------------------- AoE clear
    I("Mjollnir", 5700, {"illusions": 0.9, "summons": 0.9}, _CARRY_TANK,
      ("maelstrom",)),
    I("Maelstrom", 2950, {"illusions": 0.7, "summons": 0.7}, _CARRY,
      ("maelstrom",)),
    I("Radiance", 4700, {"illusions": 0.8, "summons": 0.8}, _CARRY_TANK),
    I("Battle Fury", 4100, {"illusions": 0.7, "summons": 0.7}, _CARRY),

    # ------------------------------------------------------------ stat items
    I("Heaven's Halberd", 3550, {"physical_dps": 0.7},
      frozenset({"tank", "initiator", "carry"}), ("sange",)),
    I("Sange and Yasha", 4100, {"silence": 0.4},
      frozenset({"carry", "ganker", "tank"}), ("sange", "yasha")),
    I("Kaya and Sange", 4100, {"silence": 0.4}, _CASTER_GANKER,
      ("sange", "kaya")),
    I("Sange", 2000, {"silence": 0.3}, frozenset({"carry", "tank"}), ("sange",)),
    I("Yasha and Kaya", 4100, {"silence": 0.4}, frozenset({"caster", "carry"}),
      ("yasha", "kaya")),
    I("Manta Style", 4650, {"silence": 0.8, "dot": 0.5}, _CARRY, ("yasha",)),
    I("Yasha", 2000, styles=_CARRY, groups=("yasha",)),
    I("Kaya", 1950, styles=_CASTER_GANKER, groups=("kaya",)),

    # --------------------------------------------------------------- casters
    I("Bloodstone", 4500, {"mana_drain": 0.8}, _CASTER),
    I("Aghanim's Scepter", 4200, turbo=0.2),
    I("Refresher Orb", 5000, styles=frozenset({"caster", "initiator"})),
    I("Octarine Core", 4800, styles=_CASTER),
    I("Aether Lens", 2275, styles=_SUPPORT_CASTER),

    # --------------------------------------------------------------- special
    I("Gem of True Sight", 900, {"invisibility": 1.0}, slot=False),
]

ITEMS = {item.name: item for item in ITEM_LIST}


def get_item(name):
    """Return the Item with ``name`` or raise a helpful KeyError."""
    try:
        return ITEMS[name]
    except KeyError:  # pragma: no cover - only triggered by edited data
        raise KeyError(
            f"Unknown item '{name}'. Known items: {', '.join(sorted(ITEMS))}"
        ) from None
