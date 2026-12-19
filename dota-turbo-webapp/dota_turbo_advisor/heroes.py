"""Hero data: Turbo-oriented core builds and the threats each hero creates.

``core`` is the six-slot target the hero wants in Turbo (boots included, in
priority order).  The engine always keeps the first two non-boots items and
re-scores the remaining slots against the enemy team.

Threat weights: 1 = noticeable, 2 = strong, 3 = defining.  Tags must exist in
``rules.THREATS`` (validated by the test-suite).
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Hero:
    key: str
    name: str
    style: str          # carry / ganker / tank / caster / support / initiator
    threats: dict       # threat tag -> weight (1..3)
    core: tuple         # six items, boots included
    aliases: tuple = ()


HERO_LIST = []


def _add(key, name, style, threats, core, aliases=()):
    HERO_LIST.append(
        Hero(key, name, style, dict(threats), tuple(core), tuple(aliases))
    )


_add("abaddon", "Abaddon", "tank", {"save": 2, "healing": 2, "physical_dps": 1},
     ["Phase Boots", "Echo Sabre", "Black King Bar", "Blade Mail",
      "Aghanim's Scepter", "Shiva's Guard"], ("abi",))
_add("alchemist", "Alchemist", "carry",
     {"physical_dps": 3, "healing": 2, "high_hp": 1},
     ["Power Treads", "Radiance", "Assault Cuirass", "Black King Bar",
      "Abyssal Blade", "Satanic"], ("alch",))
_add("ancient_apparition", "Ancient Apparition", "support",
     {"magic_burst": 2, "dot": 1},
     ["Arcane Boots", "Glimmer Cape", "Aghanim's Scepter", "Force Staff",
      "Aeon Disk", "Scythe of Vyse"], ("aa", "apparition"))
_add("anti_mage", "Anti-Mage", "carry",
     {"escape": 3, "mana_drain": 3, "physical_dps": 1},
     ["Power Treads", "Battle Fury", "Manta Style", "Black King Bar",
      "Abyssal Blade", "Butterfly"], ("am", "anti mage", "magina"))
_add("arc_warden", "Arc Warden", "carry",
     {"physical_dps": 2, "evasion": 1, "rat": 1},
     ["Power Treads", "Mjollnir", "Gleipnir", "Black King Bar", "Bloodthorn",
      "Scythe of Vyse"], ("arc",))
_add("axe", "Axe", "initiator",
     {"physical_dps": 2, "jump_in": 2, "lockdown": 2, "high_armor": 1,
      "passive_reliant": 1},
     ["Phase Boots", "Blink Dagger", "Blade Mail", "Crimson Guard",
      "Aghanim's Scepter", "Heart of Tarrasque"])
_add("bane", "Bane", "support", {"lockdown": 3, "targeted": 2, "burst": 1},
     ["Arcane Boots", "Blink Dagger", "Aether Lens", "Force Staff",
      "Glimmer Cape", "Scythe of Vyse"])
_add("batrider", "Batrider", "initiator",
     {"jump_in": 3, "escape": 2, "dot": 1, "magic_burst": 1},
     ["Boots of Travel", "Blink Dagger", "Force Staff", "Black King Bar",
      "Refresher Orb", "Shiva's Guard"], ("bat",))
_add("beastmaster", "Beastmaster", "initiator",
     {"summons": 3, "lockdown": 2, "rat": 1, "physical_dps": 1},
     ["Phase Boots", "Helm of the Dominator", "Aghanim's Scepter",
      "Assault Cuirass", "Black King Bar", "Refresher Orb"], ("bm",))
_add("bloodseeker", "Bloodseeker", "ganker",
     {"physical_dps": 2, "silence": 1, "healing": 2, "lockdown": 1},
     ["Phase Boots", "Maelstrom", "Blade Mail", "Black King Bar",
      "Sange and Yasha", "Satanic"], ("bs",))
_add("bounty_hunter", "Bounty Hunter", "ganker",
     {"invisibility": 3, "burst": 1, "armor_shred": 2},
     ["Phase Boots", "Solar Crest", "Desolator", "Black King Bar",
      "Orchid Malevolence", "Scythe of Vyse"], ("bh", "bounty"))
_add("brewmaster", "Brewmaster", "initiator",
     {"physical_dps": 2, "evasion": 2, "jump_in": 2, "lockdown": 1},
     ["Phase Boots", "Blink Dagger", "Aghanim's Scepter", "Refresher Orb",
      "Black King Bar", "Shiva's Guard"], ("brew",))
_add("bristleback", "Bristleback", "tank",
     {"physical_dps": 2, "passive_reliant": 3, "high_hp": 2, "dot": 1},
     ["Phase Boots", "Vanguard", "Aghanim's Scepter", "Black King Bar",
      "Heart of Tarrasque", "Shiva's Guard"], ("bb", "bristle"))
_add("broodmother", "Broodmother", "carry",
     {"summons": 3, "rat": 3, "physical_dps": 2},
     ["Power Treads", "Orchid Malevolence", "Black King Bar", "Nullifier",
      "Assault Cuirass", "Satanic"], ("brood",))
_add("centaur", "Centaur Warrunner", "initiator",
     {"high_hp": 3, "jump_in": 2, "physical_dps": 2, "lockdown": 1},
     ["Phase Boots", "Blink Dagger", "Crimson Guard", "Aghanim's Scepter",
      "Heart of Tarrasque", "Black King Bar"], ("centaur warrunner", "cw"))
_add("chaos_knight", "Chaos Knight", "carry",
     {"illusions": 3, "physical_dps": 3, "high_hp": 2, "burst": 1},
     ["Power Treads", "Armlet of Mordiggian", "Black King Bar",
      "Sange and Yasha", "Abyssal Blade", "Satanic"], ("ck",))
_add("chen", "Chen", "support", {"summons": 3, "healing": 3, "save": 1},
     ["Arcane Boots", "Glimmer Cape", "Force Staff", "Aghanim's Scepter",
      "Black King Bar", "Scythe of Vyse"])
_add("clinkz", "Clinkz", "carry",
     {"invisibility": 3, "summons": 1, "physical_dps": 2, "rat": 2},
     ["Power Treads", "Orchid Malevolence", "Black King Bar", "Nullifier",
      "Satanic", "Scythe of Vyse"])
_add("clockwerk", "Clockwerk", "initiator",
     {"jump_in": 3, "lockdown": 2, "physical_dps": 1},
     ["Phase Boots", "Blade Mail", "Aghanim's Scepter", "Force Staff",
      "Black King Bar", "Shiva's Guard"], ("clock",))
_add("crystal_maiden", "Crystal Maiden", "support",
     {"magic_burst": 2, "lockdown": 2},
     ["Arcane Boots", "Glimmer Cape", "Force Staff", "Aghanim's Scepter",
      "Black King Bar", "Aeon Disk"], ("cm", "maiden"))

_add("dark_seer", "Dark Seer", "initiator",
     {"dot": 2, "jump_in": 2, "illusions": 1},
     ["Arcane Boots", "Blink Dagger", "Aghanim's Scepter", "Black King Bar",
      "Shiva's Guard", "Refresher Orb"], ("ds", "seer"))
_add("dark_willow", "Dark Willow", "caster",
     {"lockdown": 2, "magic_burst": 2, "escape": 1},
     ["Arcane Boots", "Aether Lens", "Glimmer Cape", "Blink Dagger",
      "Aghanim's Scepter", "Scythe of Vyse"], ("willow", "dw"))
_add("dawnbreaker", "Dawnbreaker", "tank",
     {"healing": 3, "physical_dps": 2, "save": 2},
     ["Phase Boots", "Echo Sabre", "Assault Cuirass", "Black King Bar",
      "Aghanim's Scepter", "Heart of Tarrasque"], ("dawn",))
_add("dazzle", "Dazzle", "support",
     {"healing": 3, "save": 3, "armor_shred": 2},
     ["Arcane Boots", "Glimmer Cape", "Aether Lens", "Force Staff",
      "Aghanim's Scepter", "Aeon Disk"])
_add("death_prophet", "Death Prophet", "caster",
     {"silence": 2, "magic_burst": 2, "healing": 2, "rat": 2},
     ["Arcane Boots", "Kaya and Sange", "Black King Bar", "Shiva's Guard",
      "Aghanim's Scepter", "Heart of Tarrasque"], ("dp", "prophet"))
_add("disruptor", "Disruptor", "support",
     {"silence": 2, "lockdown": 2, "magic_burst": 2},
     ["Arcane Boots", "Glimmer Cape", "Aghanim's Scepter", "Force Staff",
      "Aeon Disk", "Scythe of Vyse"])
_add("doom", "Doom", "initiator",
     {"lockdown": 3, "targeted": 3, "high_hp": 3, "jump_in": 1},
     ["Phase Boots", "Blink Dagger", "Black King Bar", "Shiva's Guard",
      "Aghanim's Scepter", "Assault Cuirass"], ("doom bringer",))
_add("dragon_knight", "Dragon Knight", "tank",
     {"high_armor": 3, "high_hp": 3, "lockdown": 1, "passive_reliant": 2,
      "rat": 1},
     ["Power Treads", "Black King Bar", "Assault Cuirass", "Sange and Yasha",
      "Satanic", "Aghanim's Scepter"], ("dk", "dragon"))
_add("drow_ranger", "Drow Ranger", "carry",
     {"physical_dps": 3, "silence": 2, "poke": 2, "passive_reliant": 1},
     ["Power Treads", "Manta Style", "Black King Bar", "Hurricane Pike",
      "Silver Edge", "Satanic"], ("drow",))
_add("earth_spirit", "Earth Spirit", "ganker",
     {"jump_in": 2, "lockdown": 2, "escape": 2, "silence": 1},
     ["Phase Boots", "Blink Dagger", "Black King Bar", "Aghanim's Scepter",
      "Shiva's Guard", "Scythe of Vyse"], ("earth", "es"))
_add("earthshaker", "Earthshaker", "initiator",
     {"lockdown": 3, "jump_in": 3, "magic_burst": 2},
     ["Arcane Boots", "Blink Dagger", "Aghanim's Scepter", "Force Staff",
      "Black King Bar", "Refresher Orb"], ("shaker", "es"))
_add("elder_titan", "Elder Titan", "initiator",
     {"jump_in": 2, "armor_shred": 3, "lockdown": 2},
     ["Arcane Boots", "Blink Dagger", "Aghanim's Scepter", "Black King Bar",
      "Shiva's Guard", "Scythe of Vyse"], ("et", "titan"))
_add("ember_spirit", "Ember Spirit", "ganker",
     {"escape": 3, "magic_burst": 2, "physical_dps": 2, "rat": 2},
     ["Boots of Travel", "Manta Style", "Black King Bar", "Radiance",
      "Scythe of Vyse", "Shiva's Guard"], ("ember",))
_add("enchantress", "Enchantress", "support",
     {"summons": 2, "healing": 2, "poke": 1},
     ["Tranquil Boots", "Glimmer Cape", "Aghanim's Scepter", "Force Staff",
      "Black King Bar", "Scythe of Vyse"], ("ench",))
_add("enigma", "Enigma", "initiator",
     {"summons": 3, "lockdown": 3, "jump_in": 3},
     ["Arcane Boots", "Blink Dagger", "Black King Bar", "Refresher Orb",
      "Aghanim's Scepter", "Shiva's Guard"])
_add("faceless_void", "Faceless Void", "carry",
     {"lockdown": 2, "physical_dps": 2, "escape": 2},
     ["Power Treads", "Mask of Madness", "Black King Bar", "Manta Style",
      "Mjollnir", "Abyssal Blade"], ("fv", "void"))

_add("grimstroke", "Grimstroke", "support",
     {"lockdown": 2, "magic_burst": 2, "targeted": 1},
     ["Arcane Boots", "Aether Lens", "Glimmer Cape", "Blink Dagger",
      "Aghanim's Scepter", "Scythe of Vyse"], ("grim",))
_add("gyrocopter", "Gyrocopter", "carry",
     {"physical_dps": 3, "magic_burst": 1},
     ["Power Treads", "Manta Style", "Black King Bar", "Satanic",
      "Butterfly", "Mjollnir"], ("gyro",))
_add("hoodwink", "Hoodwink", "support",
     {"escape": 2, "poke": 2, "lockdown": 1},
     ["Arcane Boots", "Aether Lens", "Glimmer Cape", "Aghanim's Scepter",
      "Gleipnir", "Scythe of Vyse"], ("squirrel",))
_add("huskar", "Huskar", "carry",
     {"physical_dps": 2, "healing": 3, "high_hp": 2, "passive_reliant": 2,
      "dot": 1},
     ["Power Treads", "Armlet of Mordiggian", "Black King Bar", "Satanic",
      "Heart of Tarrasque", "Butterfly"])
_add("invoker", "Invoker", "caster",
     {"magic_burst": 3, "summons": 2, "lockdown": 1, "escape": 1},
     ["Boots of Travel", "Aghanim's Scepter", "Octarine Core", "Black King Bar",
      "Refresher Orb", "Scythe of Vyse"], ("voker", "invoke"))
_add("io", "Io", "support", {"save": 3, "healing": 3},
     ["Tranquil Boots", "Glimmer Cape", "Force Staff", "Aghanim's Scepter",
      "Heart of Tarrasque", "Black King Bar"], ("wisp",))
_add("jakiro", "Jakiro", "support",
     {"magic_burst": 2, "dot": 2, "lockdown": 2, "rat": 2},
     ["Arcane Boots", "Glimmer Cape", "Aghanim's Scepter", "Force Staff",
      "Aeon Disk", "Scythe of Vyse"])
_add("juggernaut", "Juggernaut", "carry",
     {"physical_dps": 3, "healing": 2, "escape": 2},
     ["Power Treads", "Battle Fury", "Manta Style", "Black King Bar",
      "Satanic", "Abyssal Blade"], ("jug", "jugg"))
_add("keeper_of_the_light", "Keeper of the Light", "support",
     {"mana_drain": 2, "magic_burst": 2, "poke": 1},
     ["Boots of Travel", "Glimmer Cape", "Aghanim's Scepter", "Force Staff",
      "Scythe of Vyse", "Aeon Disk"], ("kotl", "keeper"))
_add("kez", "Kez", "carry", {"physical_dps": 3, "escape": 2, "burst": 1},
     ["Power Treads", "Echo Sabre", "Black King Bar", "Sange and Yasha",
      "Abyssal Blade", "Satanic"])
_add("kunkka", "Kunkka", "ganker",
     {"physical_dps": 2, "magic_burst": 2, "lockdown": 1, "burst": 2},
     ["Power Treads", "Echo Sabre", "Black King Bar", "Aghanim's Scepter",
      "Heart of Tarrasque", "Abyssal Blade"])
_add("legion_commander", "Legion Commander", "initiator",
     {"lockdown": 3, "targeted": 3, "physical_dps": 2, "jump_in": 2},
     ["Phase Boots", "Blink Dagger", "Blade Mail", "Black King Bar",
      "Aghanim's Scepter", "Heart of Tarrasque"], ("lc", "legion"))
_add("leshrac", "Leshrac", "caster",
     {"magic_burst": 3, "dot": 2, "rat": 2, "lockdown": 1},
     ["Arcane Boots", "Bloodstone", "Black King Bar", "Shiva's Guard",
      "Aghanim's Scepter", "Kaya"], ("lesh",))
_add("lich", "Lich", "support",
     {"magic_burst": 2, "healing": 1, "lockdown": 1},
     ["Arcane Boots", "Glimmer Cape", "Aghanim's Scepter", "Force Staff",
      "Aeon Disk", "Scythe of Vyse"])
_add("lifestealer", "Lifestealer", "carry",
     {"physical_dps": 3, "healing": 3, "high_hp": 2, "burst": 1},
     ["Power Treads", "Armlet of Mordiggian", "Black King Bar",
      "Sange and Yasha", "Desolator", "Abyssal Blade"], ("ls", "naix"))
_add("lina", "Lina", "caster",
     {"magic_burst": 3, "burst": 2, "poke": 2},
     ["Arcane Boots", "Aether Lens", "Black King Bar", "Aghanim's Scepter",
      "Octarine Core", "Scythe of Vyse"])
_add("lion", "Lion", "support",
     {"lockdown": 3, "burst": 3, "mana_drain": 3},
     ["Arcane Boots", "Blink Dagger", "Glimmer Cape", "Force Staff",
      "Aghanim's Scepter", "Aeon Disk"])
_add("lone_druid", "Lone Druid", "carry",
     {"summons": 3, "rat": 2, "physical_dps": 3},
     ["Power Treads", "Orchid Malevolence", "Black King Bar",
      "Sange and Yasha", "Assault Cuirass", "Abyssal Blade"], ("ld", "bear"))
_add("luna", "Luna", "carry",
     {"physical_dps": 3, "magic_burst": 2, "rat": 1},
     ["Power Treads", "Manta Style", "Black King Bar", "Butterfly", "Satanic",
      "Eye of Skadi"])
_add("lycan", "Lycan", "carry",
     {"summons": 3, "rat": 3, "physical_dps": 3},
     ["Phase Boots", "Helm of the Dominator", "Black King Bar",
      "Assault Cuirass", "Sange and Yasha", "Abyssal Blade"], ("wolf",))

_add("magnus", "Magnus", "initiator",
     {"lockdown": 3, "jump_in": 3, "save": 1},
     ["Arcane Boots", "Blink Dagger", "Black King Bar", "Refresher Orb",
      "Aghanim's Scepter", "Shiva's Guard"], ("mag",))
_add("marci", "Marci", "ganker",
     {"physical_dps": 3, "lockdown": 1, "burst": 2, "save": 1},
     ["Phase Boots", "Echo Sabre", "Black King Bar", "Sange and Yasha",
      "Abyssal Blade", "Satanic"])
_add("mars", "Mars", "initiator",
     {"lockdown": 2, "high_hp": 2, "high_armor": 2, "jump_in": 2},
     ["Phase Boots", "Blink Dagger", "Black King Bar", "Aghanim's Scepter",
      "Refresher Orb", "Assault Cuirass"])
_add("medusa", "Medusa", "carry",
     {"physical_dps": 3, "high_hp": 3, "lockdown": 1},
     ["Power Treads", "Manta Style", "Eye of Skadi", "Black King Bar",
      "Butterfly", "Satanic"], ("dusa",))
_add("meepo", "Meepo", "carry",
     {"physical_dps": 3, "illusions": 2, "escape": 1, "lockdown": 1},
     ["Power Treads", "Blink Dagger", "Eye of Skadi", "Black King Bar",
      "Scythe of Vyse", "Satanic"])
_add("mirana", "Mirana", "carry",
     {"invisibility": 2, "magic_burst": 1, "escape": 2, "poke": 2},
     ["Power Treads", "Manta Style", "Black King Bar", "Hurricane Pike",
      "Satanic", "Scythe of Vyse"], ("potm", "mirana"))
_add("monkey_king", "Monkey King", "carry",
     {"physical_dps": 3, "escape": 2},
     ["Power Treads", "Echo Sabre", "Black King Bar", "Sange and Yasha",
      "Abyssal Blade", "Satanic"], ("mk", "monkey"))
_add("morphling", "Morphling", "carry",
     {"escape": 3, "physical_dps": 2, "burst": 2},
     ["Power Treads", "Ethereal Blade", "Eye of Skadi", "Black King Bar",
      "Manta Style", "Satanic"], ("morph",))
_add("muerta", "Muerta", "carry",
     {"physical_dps": 2, "magic_burst": 2},
     ["Power Treads", "Mage Slayer", "Black King Bar", "Hurricane Pike",
      "Bloodthorn", "Satanic"])
_add("naga_siren", "Naga Siren", "carry",
     {"illusions": 3, "physical_dps": 2, "lockdown": 1, "rat": 2},
     ["Power Treads", "Manta Style", "Diffusal Blade", "Eye of Skadi",
      "Black King Bar", "Heart of Tarrasque"], ("naga",))
_add("natures_prophet", "Nature's Prophet", "carry",
     {"summons": 3, "rat": 3, "escape": 1},
     ["Boots of Travel", "Orchid Malevolence", "Black King Bar", "Mjollnir",
      "Scythe of Vyse", "Assault Cuirass"], ("np", "prophet", "furion"))
_add("necrophos", "Necrophos", "tank",
     {"healing": 3, "magic_burst": 2, "dot": 1, "passive_reliant": 1},
     ["Arcane Boots", "Aghanim's Scepter", "Heart of Tarrasque",
      "Shiva's Guard", "Black King Bar", "Scythe of Vyse"], ("necro",))
_add("night_stalker", "Night Stalker", "ganker",
     {"silence": 2, "physical_dps": 2, "jump_in": 2, "high_hp": 1},
     ["Phase Boots", "Echo Sabre", "Black King Bar", "Sange and Yasha",
      "Assault Cuirass", "Abyssal Blade"], ("ns",))

_add("nyx_assassin", "Nyx Assassin", "ganker",
     {"invisibility": 3, "mana_drain": 3, "burst": 2, "lockdown": 1},
     ["Arcane Boots", "Blink Dagger", "Aghanim's Scepter", "Force Staff",
      "Black King Bar", "Scythe of Vyse"], ("nyx",))
_add("ogre_magi", "Ogre Magi", "support",
     {"lockdown": 2, "magic_burst": 2, "high_hp": 1},
     ["Arcane Boots", "Aghanim's Scepter", "Glimmer Cape", "Force Staff",
      "Aeon Disk", "Scythe of Vyse"], ("ogre",))
_add("omniknight", "Omniknight", "support",
     {"healing": 3, "save": 3},
     ["Guardian Greaves", "Aghanim's Scepter", "Glimmer Cape", "Blade Mail",
      "Shiva's Guard", "Heart of Tarrasque"], ("omni",))
_add("oracle", "Oracle", "support",
     {"save": 3, "healing": 3, "lockdown": 1},
     ["Arcane Boots", "Glimmer Cape", "Aether Lens", "Force Staff",
      "Aghanim's Scepter", "Aeon Disk"])
_add("outworld_destroyer", "Outworld Destroyer", "caster",
     {"magic_burst": 3, "lockdown": 1},
     ["Power Treads", "Kaya", "Black King Bar", "Shiva's Guard",
      "Scythe of Vyse", "Heart of Tarrasque"], ("od", "outworld"))
_add("pangolier", "Pangolier", "ganker",
     {"escape": 3, "physical_dps": 2, "lockdown": 1},
     ["Phase Boots", "Diffusal Blade", "Black King Bar", "Sange and Yasha",
      "Shiva's Guard", "Heart of Tarrasque"], ("pango",))
_add("phantom_assassin", "Phantom Assassin", "carry",
     {"evasion": 3, "physical_dps": 3, "escape": 1, "burst": 2},
     ["Power Treads", "Battle Fury", "Desolator", "Black King Bar",
      "Abyssal Blade", "Satanic"], ("pa", "mortred"))
_add("phantom_lancer", "Phantom Lancer", "carry",
     {"illusions": 3, "physical_dps": 2, "mana_drain": 2, "escape": 2},
     ["Power Treads", "Diffusal Blade", "Heart of Tarrasque", "Black King Bar",
      "Eye of Skadi", "Butterfly"], ("pl", "lancer"))
_add("phoenix", "Phoenix", "support",
     {"dot": 3, "healing": 2, "magic_burst": 2},
     ["Tranquil Boots", "Aghanim's Scepter", "Shiva's Guard",
      "Heart of Tarrasque", "Black King Bar", "Refresher Orb"])
_add("primal_beast", "Primal Beast", "initiator",
     {"lockdown": 2, "high_hp": 3, "jump_in": 2, "burst": 1},
     ["Phase Boots", "Black King Bar", "Aghanim's Scepter",
      "Heart of Tarrasque", "Shiva's Guard", "Assault Cuirass"], ("pb",))
_add("puck", "Puck", "ganker",
     {"escape": 3, "silence": 1, "magic_burst": 2, "lockdown": 1, "jump_in": 1},
     ["Power Treads", "Blink Dagger", "Black King Bar", "Aghanim's Scepter",
      "Octarine Core", "Scythe of Vyse"])
_add("pudge", "Pudge", "initiator",
     {"lockdown": 2, "high_hp": 2, "magic_burst": 1, "jump_in": 1},
     ["Phase Boots", "Blink Dagger", "Aghanim's Scepter", "Black King Bar",
      "Heart of Tarrasque", "Shiva's Guard"], ("butcher",))

_add("queen_of_pain", "Queen of Pain", "ganker",
     {"escape": 3, "magic_burst": 3, "dot": 1},
     ["Power Treads", "Kaya and Sange", "Black King Bar", "Aghanim's Scepter",
      "Octarine Core", "Scythe of Vyse"], ("qop", "queen"))
_add("razor", "Razor", "carry",
     {"physical_dps": 3, "lockdown": 1},
     ["Power Treads", "Black King Bar", "Eye of Skadi", "Assault Cuirass",
      "Sange and Yasha", "Satanic"])
_add("riki", "Riki", "ganker",
     {"invisibility": 3, "silence": 2, "physical_dps": 2, "escape": 1},
     ["Power Treads", "Diffusal Blade", "Black King Bar", "Sange and Yasha",
      "Abyssal Blade", "Satanic"])
_add("ringmaster", "Ringmaster", "support",
     {"magic_burst": 2, "lockdown": 2},
     ["Arcane Boots", "Glimmer Cape", "Aether Lens", "Force Staff",
      "Aghanim's Scepter", "Scythe of Vyse"], ("ring",))
_add("rubick", "Rubick", "support",
     {"magic_burst": 2, "lockdown": 1},
     ["Arcane Boots", "Blink Dagger", "Aether Lens", "Force Staff",
      "Aghanim's Scepter", "Black King Bar"])
_add("sand_king", "Sand King", "initiator",
     {"invisibility": 1, "jump_in": 3, "lockdown": 2, "dot": 1},
     ["Arcane Boots", "Blink Dagger", "Aghanim's Scepter", "Black King Bar",
      "Shiva's Guard", "Refresher Orb"], ("sk", "sand"))
_add("shadow_demon", "Shadow Demon", "support",
     {"illusions": 2, "save": 2, "lockdown": 1},
     ["Arcane Boots", "Aether Lens", "Glimmer Cape", "Force Staff",
      "Aghanim's Scepter", "Scythe of Vyse"], ("sd",))
_add("shadow_fiend", "Shadow Fiend", "carry",
     {"physical_dps": 3, "magic_burst": 2, "armor_shred": 2},
     ["Power Treads", "Black King Bar", "Silver Edge", "Satanic",
      "Butterfly", "Abyssal Blade"], ("sf", "nevermore"))
_add("shadow_shaman", "Shadow Shaman", "support",
     {"lockdown": 3, "summons": 2, "rat": 2},
     ["Arcane Boots", "Blink Dagger", "Aghanim's Scepter", "Refresher Orb",
      "Force Staff", "Scythe of Vyse"], ("ss", "shaman", "rhasta"))
_add("silencer", "Silencer", "support",
     {"silence": 3, "magic_burst": 1, "mana_drain": 1},
     ["Tranquil Boots", "Glimmer Cape", "Force Staff", "Aghanim's Scepter",
      "Scythe of Vyse", "Aeon Disk"])
_add("skywrath_mage", "Skywrath Mage", "support",
     {"magic_burst": 3, "silence": 2, "burst": 3, "lockdown": 1},
     ["Arcane Boots", "Aether Lens", "Force Staff", "Aghanim's Scepter",
      "Aeon Disk", "Scythe of Vyse"], ("sky", "skywrath"))
_add("slardar", "Slardar", "initiator",
     {"armor_shred": 3, "lockdown": 2, "jump_in": 2, "physical_dps": 2},
     ["Phase Boots", "Blink Dagger", "Black King Bar", "Sange and Yasha",
      "Assault Cuirass", "Abyssal Blade"], ("slardar", "slar"))
_add("slark", "Slark", "carry",
     {"invisibility": 2, "escape": 2, "physical_dps": 2},
     ["Power Treads", "Diffusal Blade", "Black King Bar", "Sange and Yasha",
      "Eye of Skadi", "Satanic"])
_add("snapfire", "Snapfire", "support",
     {"magic_burst": 2, "dot": 1, "lockdown": 1},
     ["Arcane Boots", "Glimmer Cape", "Aghanim's Scepter", "Force Staff",
      "Aeon Disk", "Shiva's Guard"], ("snap", "mortimer"))
_add("sniper", "Sniper", "carry",
     {"physical_dps": 3, "poke": 3},
     ["Power Treads", "Mjollnir", "Black King Bar", "Manta Style", "Satanic",
      "Hurricane Pike"], ("sniper", "dwarf"))
_add("spectre", "Spectre", "carry",
     {"physical_dps": 2, "escape": 2, "rat": 1},
     ["Power Treads", "Radiance", "Manta Style", "Heart of Tarrasque",
      "Black King Bar", "Eye of Skadi"], ("spec",))
_add("spirit_breaker", "Spirit Breaker", "ganker",
     {"jump_in": 3, "lockdown": 3, "physical_dps": 2},
     ["Phase Boots", "Black King Bar", "Sange and Yasha", "Assault Cuirass",
      "Satanic", "Abyssal Blade"], ("sb", "barathrum"))
_add("storm_spirit", "Storm Spirit", "ganker",
     {"escape": 3, "magic_burst": 3, "lockdown": 1},
     ["Power Treads", "Kaya", "Black King Bar", "Scythe of Vyse",
      "Shiva's Guard", "Bloodstone"], ("storm",))
_add("sven", "Sven", "carry",
     {"physical_dps": 3, "lockdown": 1},
     ["Power Treads", "Echo Sabre", "Black King Bar", "Sange and Yasha",
      "Daedalus", "Satanic"], ("sven",))

_add("templar_assassin", "Templar Assassin", "ganker",
     {"invisibility": 2, "burst": 3, "physical_dps": 3},
     ["Power Treads", "Blink Dagger", "Desolator", "Black King Bar",
      "Satanic", "Bloodthorn"], ("ta", "templar"))
_add("terrorblade", "Terrorblade", "carry",
     {"illusions": 3, "physical_dps": 3, "high_armor": 2, "rat": 1},
     ["Power Treads", "Manta Style", "Black King Bar", "Eye of Skadi",
      "Butterfly", "Satanic"], ("tb", "terrorblade"))
_add("tidehunter", "Tidehunter", "initiator",
     {"lockdown": 2, "high_hp": 2, "jump_in": 3, "passive_reliant": 2,
      "high_armor": 1},
     ["Phase Boots", "Blink Dagger", "Black King Bar", "Refresher Orb",
      "Shiva's Guard", "Assault Cuirass"], ("tide",))
_add("timbersaw", "Timbersaw", "tank",
     {"high_armor": 3, "passive_reliant": 3, "magic_burst": 2, "high_hp": 1},
     ["Arcane Boots", "Bloodstone", "Aghanim's Scepter", "Shiva's Guard",
      "Black King Bar", "Heart of Tarrasque"], ("timber",))
_add("tinker", "Tinker", "caster",
     {"magic_burst": 3, "escape": 2, "poke": 3, "rat": 2},
     ["Boots of Travel", "Blink Dagger", "Aghanim's Scepter", "Kaya",
      "Shiva's Guard", "Scythe of Vyse"], ("tink",))
_add("tiny", "Tiny", "ganker",
     {"burst": 3, "magic_burst": 3, "lockdown": 2, "jump_in": 2},
     ["Power Treads", "Blink Dagger", "Black King Bar", "Aghanim's Scepter",
      "Echo Sabre", "Abyssal Blade"])
_add("treant_protector", "Treant Protector", "support",
     {"healing": 2, "invisibility": 2, "lockdown": 2, "save": 2},
     ["Arcane Boots", "Blink Dagger", "Aghanim's Scepter", "Force Staff",
      "Glimmer Cape", "Aeon Disk"], ("treant",))
_add("troll_warlord", "Troll Warlord", "carry",
     {"physical_dps": 3, "lockdown": 2},
     ["Power Treads", "Black King Bar", "Sange and Yasha", "Satanic",
      "Abyssal Blade", "Butterfly"], ("troll",))
_add("tusk", "Tusk", "ganker",
     {"lockdown": 3, "jump_in": 3, "save": 1, "burst": 1},
     ["Phase Boots", "Blink Dagger", "Black King Bar", "Aghanim's Scepter",
      "Shiva's Guard", "Heart of Tarrasque"], ("tuskar",))

_add("underlord", "Underlord", "tank",
     {"high_hp": 3, "rat": 2, "lockdown": 1, "magic_burst": 2},
     ["Arcane Boots", "Aghanim's Scepter", "Shiva's Guard", "Black King Bar",
      "Heart of Tarrasque", "Assault Cuirass"], ("ul", "pit lord"))
_add("undying", "Undying", "tank",
     {"summons": 2, "high_hp": 2, "healing": 1, "dot": 1},
     ["Arcane Boots", "Aghanim's Scepter", "Shiva's Guard",
      "Heart of Tarrasque", "Pipe of Insight", "Blade Mail"], ("dirge",))
_add("ursa", "Ursa", "ganker",
     {"physical_dps": 3, "burst": 3, "lockdown": 1},
     ["Phase Boots", "Blink Dagger", "Black King Bar", "Sange and Yasha",
      "Satanic", "Abyssal Blade"], ("ursa", "fuzzy"))
_add("vengeful_spirit", "Vengeful Spirit", "support",
     {"armor_shred": 2, "save": 1, "burst": 1},
     ["Arcane Boots", "Glimmer Cape", "Force Staff", "Aghanim's Scepter",
      "Aether Lens", "Aeon Disk"], ("vs", "venge"))
_add("venomancer", "Venomancer", "support",
     {"dot": 3, "summons": 2, "rat": 2},
     ["Arcane Boots", "Aghanim's Scepter", "Force Staff", "Glimmer Cape",
      "Shiva's Guard", "Scythe of Vyse"], ("veno",))
_add("viper", "Viper", "carry",
     {"dot": 2, "physical_dps": 2, "poke": 2, "passive_reliant": 2},
     ["Power Treads", "Black King Bar", "Sange and Yasha", "Eye of Skadi",
      "Satanic", "Butterfly"])
_add("visage", "Visage", "ganker",
     {"summons": 3, "physical_dps": 2, "burst": 2},
     ["Power Treads", "Aghanim's Scepter", "Black King Bar",
      "Assault Cuirass", "Solar Crest", "Scythe of Vyse"])
_add("void_spirit", "Void Spirit", "ganker",
     {"escape": 3, "burst": 2, "magic_burst": 2, "lockdown": 1},
     ["Power Treads", "Kaya", "Black King Bar", "Aghanim's Scepter",
      "Scythe of Vyse", "Shiva's Guard"], ("void spirit",))
_add("warlock", "Warlock", "support",
     {"summons": 2, "healing": 2, "magic_burst": 1, "lockdown": 1},
     ["Arcane Boots", "Glimmer Cape", "Aghanim's Scepter", "Refresher Orb",
      "Force Staff", "Aeon Disk"])
_add("weaver", "Weaver", "carry",
     {"invisibility": 2, "escape": 3, "physical_dps": 2, "armor_shred": 1},
     ["Power Treads", "Maelstrom", "Black King Bar", "Satanic", "Desolator",
      "Butterfly"])
_add("windranger", "Windranger", "ganker",
     {"evasion": 3, "escape": 2, "physical_dps": 2, "lockdown": 2},
     ["Power Treads", "Maelstrom", "Black King Bar", "Monkey King Bar",
      "Scythe of Vyse", "Satanic"], ("wr", "wind"))
_add("winter_wyvern", "Winter Wyvern", "support",
     {"save": 2, "healing": 1, "lockdown": 2, "magic_burst": 1},
     ["Arcane Boots", "Glimmer Cape", "Aghanim's Scepter", "Force Staff",
      "Aeon Disk", "Scythe of Vyse"], ("ww", "wyvern"))
_add("witch_doctor", "Witch Doctor", "support",
     {"healing": 3, "lockdown": 2, "dot": 2, "summons": 1},
     ["Arcane Boots", "Glimmer Cape", "Aghanim's Scepter", "Force Staff",
      "Aeon Disk", "Scythe of Vyse"], ("wd", "doctor"))
_add("wraith_king", "Wraith King", "carry",
     {"physical_dps": 3, "summons": 1, "high_hp": 2, "lockdown": 1},
     ["Power Treads", "Armlet of Mordiggian", "Black King Bar", "Radiance",
      "Satanic", "Assault Cuirass"], ("wk", "skeleton king"))
_add("zeus", "Zeus", "caster",
     {"magic_burst": 3, "poke": 3, "burst": 2},
     ["Arcane Boots", "Aghanim's Scepter", "Kaya", "Black King Bar",
      "Refresher Orb", "Octarine Core"], ("zuus",))

HEROES = {hero.key: hero for hero in HERO_LIST}
HERO_BY_NAME = {hero.name: hero for hero in HERO_LIST}


def _norm(text):
    """Lower-case and drop everything that is not a letter or digit."""
    return "".join(ch for ch in str(text).lower() if ch.isalnum())


def _build_lookup():
    lookup = {}
    for hero in HERO_LIST:
        names = {hero.key, hero.key.replace("_", " "), hero.name, *hero.aliases}
        for name in names:
            key = _norm(name)
            if key:
                lookup.setdefault(key, set()).add(hero.key)
    return lookup


_LOOKUP = _build_lookup()


def resolve_hero(text):
    """Resolve a hero name, key, alias or unique partial name to a Hero.

    Raises KeyError with a readable message when the input is unknown or
    ambiguous.
    """
    query = _norm(text)
    if not query:
        raise KeyError("Please give a hero name.")
    if query in HEROES:
        return HEROES[query]
    hits = _LOOKUP.get(query)
    if hits:
        if len(hits) == 1:
            return HEROES[next(iter(hits))]
        names = ", ".join(sorted(HEROES[key].name for key in hits))
        raise KeyError(f"'{text}' is ambiguous: {names}")
    partial = sorted(
        key for key in HEROES
        if query in _norm(HEROES[key].name) or query in key
    )
    if len(partial) == 1:
        return HEROES[partial[0]]
    if partial:
        names = ", ".join(HEROES[key].name for key in partial[:8])
        raise KeyError(f"'{text}' matches several heroes: {names}")
    raise KeyError(f"Unknown hero '{text}'.")


def search_heroes(text):
    """Return heroes matching ``text`` by name, key alias, ranked best first.

    Matching is case/punctuation insensitive and substring based, so ``pa``,
    ``phantom a`` and ``qop`` all work.  Prefix matches (including aliases)
    rank before plain substring matches.
    """
    query = _norm(text)
    ranked = []
    for hero in HERO_LIST:
        terms = [_norm(hero.name), hero.key, _norm(hero.key.replace("_", " "))]
        terms.extend(_norm(alias) for alias in hero.aliases)
        terms = [term for term in terms if term]
        if not query or any(query in term for term in terms):
            exact = query in terms
            prefix = any(term.startswith(query) for term in terms)
            rank = 0 if exact else (1 if prefix else 2)
            ranked.append((rank, len(hero.name), hero.name, hero))
    ranked.sort(key=lambda item: item[:3])
    return [hero for _rank, _length, _name, hero in ranked]

