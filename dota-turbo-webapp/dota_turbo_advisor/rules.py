"""Threat descriptions, Turbo advice and per-style starting notes."""

# tag -> (short label, what to buy / how to play around it)
THREATS = {
    "physical_dps": (
        "Physical right-click",
        "Armor/evasion and kite tools: Assault Cuirass, Shiva's Guard, "
        "Butterfly, Crimson Guard, Ghost Scepter, Blade Mail.",
    ),
    "magic_burst": (
        "Magic burst",
        "Black King Bar, Pipe of Insight, Eternal Shroud, Mage Slayer, "
        "Glimmer Cape.",
    ),
    "evasion": (
        "Evasion",
        "Monkey King Bar (true strike) or Silver Edge (Break) - plain "
        "right-clicks will miss.",
    ),
    "invisibility": (
        "Invisibility",
        "Dust of Appearance + Sentry Wards every fight, Gem of True Sight "
        "once it is safe to hold it.",
    ),
    "illusions": (
        "Illusions",
        "AoE clear: Mjollnir/Maelstrom, Radiance, Battle Fury, Gleipnir, "
        "Crimson Guard.",
    ),
    "summons": (
        "Summons & wards",
        "Mjollnir, Radiance, Battle Fury, Gleipnir, Crimson Guard, "
        "Shiva's Guard.",
    ),
    "healing": (
        "Healing / regen",
        "Anti-heal: Spirit Vessel, Eye of Skadi, Shiva's Guard; then burst "
        "the target.",
    ),
    "high_hp": (
        "Tanky, high HP",
        "Eye of Skadi, Spirit Vessel and steady damage; don't dump "
        "everything into one burst.",
    ),
    "high_armor": (
        "High armor",
        "Desolator or Solar Crest to shred armor, Assault Cuirass on your "
        "team, or lean on magic damage.",
    ),
    "lockdown": (
        "Long lockdown",
        "Black King Bar, Linken's Sphere, Aeon Disk, Lotus Orb.",
    ),
    "silence": (
        "Silence",
        "Dispels and immunity: Black King Bar, Manta Style, Eul's Scepter, "
        "Guardian Greaves.",
    ),
    "burst": (
        "Single-target burst",
        "Black King Bar, Aeon Disk, Ghost Scepter (supports), Glimmer Cape, "
        "Linken's Sphere.",
    ),
    "dot": (
        "Damage over time",
        "Pipe of Insight, Eternal Shroud, Black King Bar; Manta Style / "
        "Guardian Greaves to dispel.",
    ),
    "escape": (
        "High mobility",
        "Roots and hex: Rod of Atos, Gleipnir, Scythe of Vyse, Abyssal "
        "Blade, Orchid Malevolence.",
    ),
    "targeted": (
        "Point-and-click spells",
        "Linken's Sphere or Lotus Orb.",
    ),
    "passive_reliant": (
        "Relies on a strong passive",
        "Silver Edge (Break), then burst them down.",
    ),
    "mana_drain": (
        "Mana burn / drain",
        "Magic Wand, Soul Ring, Arcane Boots, Bloodstone.",
    ),
    "armor_shred": (
        "Armor reduction",
        "Extra armor from Assault Cuirass / Shiva's Guard and good "
        "positioning.",
    ),
    "jump_in": (
        "Jump-in initiation",
        "Vision (wards), Black King Bar, Linken's Sphere, Aeon Disk; "
        "don't clump up.",
    ),
    "poke": (
        "Long-range poke",
        "Blink Dagger / Force Staff to close the gap or escape, Magic Wand "
        "for sustain, Black King Bar.",
    ),
    "rat": (
        "Split-push pressure",
        "Boots of Travel, wave clear (Mjollnir / Radiance), defensive "
        "vision, kill the pusher.",
    ),
    "save": (
        "Enemy saves",
        "Nullifier (blocks saves) and Scythe of Vyse; burst the saver "
        "before the carry.",
    ),
}

THREAT_ORDER = {tag: index for index, tag in enumerate(THREATS)}

TURBO_NOTES = [
    "Turbo doubles gold and XP: skip Hand of Midas and small farming items, "
    "go straight for high-impact items.",
    "Keep one flexible slot - sell a farming item for a counter item once the "
    "enemy lineup shows its timings.",
    "Detection (Dust, Sentry Wards) and a Gem do not count toward the six "
    "items but are mandatory against invisible heroes.",
    "Buyback is cheap in Turbo: save gold after big fights instead of "
    "greeding one more component.",
]

STARTING_ITEMS = {
    "carry": "Tango + Quelling Blade + slippers/circlet, then rush your first "
             "big item (Turbo gold arrives fast).",
    "ganker": "Tango, Wind Lace/Boots, Magic Wand - rotate for early kills "
              "and snowball.",
    "tank": "Tango, Ring of Health/Vanguard parts, Magic Wand - you can "
            "jungle and shrug off harass.",
    "caster": "Tango, Magic Wand, Null Talisman/Boots - rush mana regen and "
              "your Aghanim's timing.",
    "support": "Tango, Obs/Sentry wards, Magic Wand, Boots - keep Dust ready "
               "for invisible enemies.",
    "initiator": "Tango, Boots, Magic Wand - rush Blink Dagger and fight on "
                 "your ultimate.",
}


def threat_label(tag):
    return THREATS.get(tag, (tag, ""))[0]


def threat_advice(tag):
    return THREATS.get(tag, (tag, ""))[1]
