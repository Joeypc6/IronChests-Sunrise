"""Writes Iron Chests' W guide (GuideME, AE2's page format) into assets/ironchest/ae2guide, English and German.

Run from the mod folder: python tools/make_guide.py
Each page has AE2's front matter (navigation title, parent, position, icon, item_ids); index.json is built from it.
"""

import json
import os
import shutil

ID = "ironchest"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "assets", ID, "ae2guide")

# (file, block, slots, rows x columns, made from, upgrades in, upgrades out, English note, German note)
CHESTS = [
    ("copperchest", "Copper Chest", "Kupfertruhe", 45, "5 x 9", "copper ingots around a chest", "Kupferbarren um eine Truhe",
     ["wood_copper_upgrade"], ["copper_iron_upgrade", "copper_steel_upgrade", "copper_silver_upgrade"], "", ""),
    ("iron_chest", "Iron Chest", "Eisentruhe", 54, "6 x 9", "iron ingots and glass around a copper chest, or iron around a chest",
     "Eisenbarren und Glas um eine Kupfertruhe, oder Eisen um eine Truhe",
     ["wood_iron_upgrade", "copper_iron_upgrade"], ["iron_gold_upgrade", "iron_steel_upgrade", "iron_silver_upgrade"], "", ""),
    ("steel_chest", "Steel Chest", "Stahltruhe", 72, "8 x 9", "steel ingots and glass around an iron chest", "Stahlbarren und Glas um eine Eisentruhe",
     ["iron_steel_upgrade", "copper_steel_upgrade"], ["steel_gold_upgrade"],
     "Steel comes from other mods (`c:ingots/steel`).", "Stahl kommt aus anderen Mods (`c:ingots/steel`)."),
    ("silver_chest", "Silver Chest", "Silbertruhe", 72, "8 x 9", "silver ingots and glass around an iron chest", "Silberbarren und Glas um eine Eisentruhe",
     ["iron_silver_upgrade", "copper_silver_upgrade"], ["silver_gold_upgrade"],
     "Silver comes from other mods (`c:ingots/silver`).", "Silber kommt aus anderen Mods (`c:ingots/silver`)."),
    ("gold_chest", "Gold Chest", "Goldtruhe", 81, "9 x 9", "gold ingots and glass around a steel or silver chest", "Goldbarren und Glas um eine Stahl- oder Silbertruhe",
     ["iron_gold_upgrade", "steel_gold_upgrade", "silver_gold_upgrade"], ["gold_diamond_upgrade"], "", ""),
    ("diamond_chest", "Diamond Chest", "Diamanttruhe", 108, "9 x 12", "diamonds and glass around a gold chest", "Diamanten und Glas um eine Goldtruhe",
     ["gold_diamond_upgrade"], ["diamond_crystal_upgrade", "diamond_obsidian_upgrade", "diamond_dark_steel_upgrade"], "", ""),
    ("crystal_chest", "Crystal Chest", "Kristalltruhe", 108, "9 x 12", "glass around a diamond or obsidian chest", "Glas um eine Diamant- oder Obsidiantruhe",
     ["diamond_crystal_upgrade"], ["crystal_dark_steel_upgrade"],
     "You can see into it: its eight biggest stacks are shown inside (turning, with `transparentRenderSpin`).",
     "Man sieht hinein: Die acht größten Stapel sind darin zu sehen (drehend mit `transparentRenderSpin`)."),
    ("obsidian_chest", "Obsidian Chest", "Obsidiantruhe", 108, "9 x 12", "obsidian around a diamond or crystal chest", "Obsidian um eine Diamant- oder Kristalltruhe",
     ["diamond_obsidian_upgrade"], ["obsidian_netherite_upgrade", "obsidian_dark_steel_upgrade"],
     "**Blast proof**: no explosion breaks it.", "**Explosionsfest**: Keine Explosion zerstört sie."),
    ("netherite_chest", "Netherite Chest", "Netherittruhe", 135, "9 x 15", "netherite ingots and obsidian around an obsidian chest", "Netheritbarren und Obsidian um eine Obsidiantruhe",
     ["obsidian_netherite_upgrade"], [], "**Blast proof**, like the obsidian chest.", "**Explosionsfest** wie die Obsidiantruhe."),
    ("dark_steel_chest", "Dark Steel Chest", "Dunkelstahltruhe", 135, "9 x 15", "dark steel ingots and obsidian around a diamond, crystal or obsidian chest",
     "Dunkelstahlbarren und Obsidian um eine Diamant-, Kristall- oder Obsidiantruhe",
     ["diamond_dark_steel_upgrade", "crystal_dark_steel_upgrade", "obsidian_dark_steel_upgrade"], [],
     "Dark steel comes from other mods (`c:ingots/dark_steel`).", "Dunkelstahl kommt aus anderen Mods (`c:ingots/dark_steel`)."),
]

UPGRADE_NAMES = {
    "iron_gold_upgrade": ("Iron to Gold", "Eisen zu Gold"), "gold_diamond_upgrade": ("Gold to Diamond", "Gold zu Diamant"),
    "copper_silver_upgrade": ("Copper to Silver", "Kupfer zu Silber"), "silver_gold_upgrade": ("Silver to Gold", "Silber zu Gold"),
    "copper_steel_upgrade": ("Copper to Steel", "Kupfer zu Stahl"), "steel_gold_upgrade": ("Steel to Gold", "Stahl zu Gold"),
    "copper_iron_upgrade": ("Copper to Iron", "Kupfer zu Eisen"), "diamond_crystal_upgrade": ("Diamond to Crystal", "Diamant zu Kristall"),
    "wood_iron_upgrade": ("Wood to Iron", "Holz zu Eisen"), "wood_copper_upgrade": ("Wood to Copper", "Holz zu Kupfer"),
    "diamond_obsidian_upgrade": ("Diamond to Obsidian", "Diamant zu Obsidian"), "obsidian_netherite_upgrade": ("Obsidian to Netherite", "Obsidian zu Netherit"),
    "diamond_dark_steel_upgrade": ("Diamond to Dark Steel", "Diamant zu Dunkelstahl"), "crystal_dark_steel_upgrade": ("Crystal to Dark Steel", "Kristall zu Dunkelstahl"),
    "obsidian_dark_steel_upgrade": ("Obsidian to Dark Steel", "Obsidian zu Dunkelstahl"), "iron_steel_upgrade": ("Iron to Steel", "Eisen zu Stahl"),
    "iron_silver_upgrade": ("Iron to Silver", "Eisen zu Silber"),
}

pages = {}  # (lang, file) -> (front matter dict, body)


def page(lang, f, title, body, parent=None, position=0, icon=None, items=()):
    pages[(lang, f)] = ({"title": title, "parent": parent, "position": position, "icon": icon, "items": list(items)}, body)


def scene_row(blocks):
    return "<GameScene zoom=\"4\" interactive={true}>\n  <ImportStructure src=\"scenes/%s.snbt\" />\n</GameScene>\n" % blocks


def write_scene(name, blocks):
    palette, rows = [], []
    for x, y, z, b, props in blocks:
        key = (b, tuple(sorted(props.items())))
        if key not in palette:
            palette.append(key)
        rows.append((x, y, z, palette.index(key)))
    size = [max(b[i] for b in blocks) + 1 for i in range(3)]
    pal = ",\n    ".join(
        "{Name:\"%s\"%s}" % (b, (",Properties:{" + ",".join(f'{k}:"{v}"' for k, v in p) + "}") if p else "") for b, p in palette)
    rows_s = ",\n    ".join("{pos:[%d,%d,%d],state:%d}" % r for r in rows)
    text = "{\n  DataVersion: 4325,\n  size: [%d, %d, %d],\n  palette: [\n    %s\n  ],\n  blocks: [\n    %s\n  ]\n}\n" % (*size, pal, rows_s)
    os.makedirs(os.path.join(OUT, "scenes"), exist_ok=True)
    with open(os.path.join(OUT, "scenes", f"{name}.snbt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    order = ["copperchest", "iron_chest", "steel_chest", "silver_chest", "gold_chest", "diamond_chest", "crystal_chest",
             "obsidian_chest", "netherite_chest", "dark_steel_chest", "dirt_chest"]
    write_scene("tiers", [(i, 0, 0, f"{ID}:{b}", {"facing": "south"}) for i, b in enumerate(order)])
    write_scene("hopper", [(0, 1, 0, "minecraft:hopper", {"facing": "down"}), (0, 0, 0, f"{ID}:iron_chest", {"facing": "south"}),
                           (1, 0, 0, "minecraft:comparator", {"facing": "west"}), (2, 0, 0, "minecraft:redstone_wire", {})])

    # ---- English
    rows = "\n".join(f"| <ItemLink id=\"{c[0]}\" /> | {c[3]} | {c[4]} |" for c in CHESTS)
    page("en", "index.md", "Iron Chests", f"""# Iron Chests

Bigger chests, in tiers. Each one holds more than the last, and an upgrade turns a chest into the next tier where it
stands, contents and all.

{scene_row("tiers")}
| Chest | Slots | Rows x columns |
|---|---|---|
{rows}
| <ItemLink id="dirt_chest" /> | 1 | 1 |

- [Upgrades](upgrades.md): chest to chest, in place
- [Hoppers and comparators](automation.md)
- [Options](config.md)
""", position=0, icon=f"{ID}:iron_chest")
    for i, c in enumerate(CHESTS):
        f, en, _, slots, grid, how, _, ins, outs, note, _ = c
        up_in = ", ".join(f"<ItemLink id=\"{u}\" />" for u in ins)
        up_out = ", ".join(f"<ItemLink id=\"{u}\" />" for u in outs)
        lines = [f"# {en}", "", f"{slots} slots ({grid}). Craft it from {how}.", ""]
        if note:
            lines += [note, ""]
        lines += ["<BlockImage id=\"%s\" scale=\"4\" />" % f, ""]
        if up_in:
            lines += [f"Upgraded to from: {up_in}.", ""]
        if up_out:
            lines += [f"Upgrades to the next tier: {up_out}.", ""]
        lines += [f"<RecipeFor id=\"{f}\" />", ""]
        page("en", f"{f}.md", en, "\n".join(lines), parent="index.md", position=10 + i * 10, icon=f"{ID}:{f}", items=[f"{ID}:{f}"])
    page("en", "dirt_chest.md", "DirtChest 9000!", """# DirtChest 9000!

Stores up to ONE stack of dirt! Revolutionary technology!

- One slot, which takes only dirt.
- Placed for the first time, it comes with its guide book inside. A dug-up DirtChest keeps no book, and breaking it
  never drops the book.

<BlockImage id="dirt_chest" scale="4" />

<RecipeFor id="dirt_chest" />
""", parent="index.md", position=120, icon=f"{ID}:dirt_chest", items=[f"{ID}:dirt_chest"])
    ups = "\n".join(f"- <ItemLink id=\"{u}\" />" for u in UPGRADE_NAMES)
    page("en", "upgrades.md", "Upgrades", f"""# Upgrades

Use an upgrade on its chest to turn it into the next tier in place. The contents stay, the chest keeps facing the same
way, and the upgrade is used up. The wood upgrades work on vanilla chests (one half of a double chest at a time).

- Nobody may have the chest open.
- Craft an upgrade from the new tier's material around the old tier's.

{ups}

<RecipeFor id="iron_gold_upgrade" />
""", parent="index.md", position=200, icon=f"{ID}:iron_gold_upgrade", items=[f"{ID}:{u}" for u in UPGRADE_NAMES])
    page("en", "automation.md", "Hoppers and comparators", f"""# Hoppers and comparators

Every chest is a normal container: hoppers and pipes put items in from any side and take them out from any side, and a
comparator reads how full it is.

{scene_row("hopper")}
- Opening a chest needs the space above it free: no solid block, no sitting cat.
- The lid opens while anyone has the chest open.
""", parent="index.md", position=210, icon="minecraft:hopper")
    page("en", "config.md", "Options", """# Options

`config/ironchest.toml`, the Java mod's options:

- `ocelotsBlockChests` (true): a cat sitting on a chest keeps it shut.
- `transparentRenderInside` (true): the crystal chest shows its contents.
- `transparentRenderDistance` (128): how far away they are shown, in blocks.
- `transparentRenderSpin` (false): the shown stacks turn, as in the original. Off by default because turning costs
  more with many crystal chests in view.
- `blocklistUpgrades` ([]): upgrades that won't work, as `"IRON:GOLD"`.
""", parent="index.md", position=220, icon="minecraft:writable_book")

    # ---- German
    rows_de = "\n".join(f"| <ItemLink id=\"{c[0]}\" /> | {c[3]} | {c[4]} |" for c in CHESTS)
    page("de", "index.md", "Iron Chests", f"""# Iron Chests

Größere Truhen in Stufen. Jede fasst mehr als die vorige, und ein Upgrade macht eine Truhe an Ort und Stelle zur
nächsten Stufe, samt Inhalt.

{scene_row("tiers")}
| Truhe | Plätze | Reihen x Spalten |
|---|---|---|
{rows_de}
| <ItemLink id="dirt_chest" /> | 1 | 1 |

- [Upgrades](upgrades.md): von Truhe zu Truhe, an Ort und Stelle
- [Trichter und Komparatoren](automation.md)
- [Optionen](config.md)
""", position=0, icon=f"{ID}:iron_chest")
    for i, c in enumerate(CHESTS):
        f, _, de, slots, grid, _, how_de, ins, outs, _, note_de = c
        up_in = ", ".join(f"<ItemLink id=\"{u}\" />" for u in ins)
        up_out = ", ".join(f"<ItemLink id=\"{u}\" />" for u in outs)
        lines = [f"# {de}", "", f"{slots} Plätze ({grid}). Hergestellt aus {how_de}.", ""]
        if note_de:
            lines += [note_de, ""]
        lines += ["<BlockImage id=\"%s\" scale=\"4\" />" % f, ""]
        if up_in:
            lines += [f"Entsteht durch: {up_in}.", ""]
        if up_out:
            lines += [f"Weiter zur nächsten Stufe: {up_out}.", ""]
        lines += [f"<RecipeFor id=\"{f}\" />", ""]
        page("de", f"{f}.md", de, "\n".join(lines), parent="index.md", position=10 + i * 10, icon=f"{ID}:{f}", items=[f"{ID}:{f}"])
    page("de", "dirt_chest.md", "DirtChest 9000!", """# DirtChest 9000!

Speichert bis zu EINEN Stapel Erde! Revolutionäre Technik!

- Ein Platz, der nur Erde nimmt.
- Beim ersten Aufstellen liegt ihr Handbuch darin. Eine abgebaute DirtChest bekommt kein neues, und beim Abbauen fällt
  das Handbuch nie heraus.

<BlockImage id="dirt_chest" scale="4" />

<RecipeFor id="dirt_chest" />
""", parent="index.md", position=120, icon=f"{ID}:dirt_chest", items=[f"{ID}:dirt_chest"])
    ups_de = "\n".join(f"- <ItemLink id=\"{u}\" />" for u in UPGRADE_NAMES)
    page("de", "upgrades.md", "Upgrades", f"""# Upgrades

Benutze ein Upgrade auf seiner Truhe, und sie wird an Ort und Stelle zur nächsten Stufe. Der Inhalt bleibt, die Truhe
schaut weiter in dieselbe Richtung, und das Upgrade ist verbraucht. Die Holz-Upgrades wirken auf normale Truhen (bei
einer Doppeltruhe je eine Hälfte).

- Niemand darf die Truhe offen haben.
- Hergestellt aus dem Material der neuen Stufe um das der alten.

{ups_de}

<RecipeFor id="iron_gold_upgrade" />
""", parent="index.md", position=200, icon=f"{ID}:iron_gold_upgrade", items=[f"{ID}:{u}" for u in UPGRADE_NAMES])
    page("de", "automation.md", "Trichter und Komparatoren", f"""# Trichter und Komparatoren

Jede Truhe ist ein normaler Behälter: Trichter und Rohre legen von jeder Seite hinein und nehmen von jeder Seite
heraus, und ein Komparator misst, wie voll sie ist.

{scene_row("hopper")}
- Zum Öffnen muss über der Truhe frei sein: kein fester Block, keine sitzende Katze.
- Der Deckel ist offen, solange jemand die Truhe offen hat.
""", parent="index.md", position=210, icon="minecraft:hopper")
    page("de", "config.md", "Optionen", """# Optionen

`config/ironchest.toml`, die Optionen des Java-Mods:

- `ocelotsBlockChests` (true): Eine sitzende Katze hält die Truhe zu.
- `transparentRenderInside` (true): Die Kristalltruhe zeigt ihren Inhalt.
- `transparentRenderDistance` (128): wie weit er zu sehen ist, in Blöcken.
- `transparentRenderSpin` (false): Die gezeigten Stapel drehen sich wie im Original. Standardmäßig aus, weil das Drehen
  mit vielen Kristalltruhen in Sicht mehr kostet.
- `blocklistUpgrades` ([]): Upgrades, die nicht gehen, als `"IRON:GOLD"`.
""", parent="index.md", position=220, icon="minecraft:writable_book")

    index = {"items": {}, "titles": {}, "parents": {}, "positions": {}, "icons": {}, "categories": {}, "requires": {}, "titles_de_de": {}}
    for (lang, f), (fm, body) in pages.items():
        head = ["---", "navigation:", f"  title: {fm['title']}"]
        if fm["parent"]:
            head.append(f"  parent: {fm['parent']}")
        head.append(f"  position: {fm['position']}")
        if fm["icon"]:
            head.append(f"  icon: {fm['icon']}")
        if fm["items"]:
            head.append("item_ids:")
            head += [f"- {i}" for i in fm["items"]]
        head.append("---")
        sub = "" if lang == "en" else "_de_de"
        path = os.path.join(OUT, sub, f)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(head) + "\n\n" + body)
        if lang == "en":
            for i in fm["items"]:
                index["items"][i] = f
            index["titles"][f] = fm["title"]
            if fm["parent"]:
                index["parents"][f] = fm["parent"]
            index["positions"][f] = str(fm["position"])
            if fm["icon"]:
                index["icons"][f] = fm["icon"]
        else:
            index["titles_de_de"][f] = fm["title"]
    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(index, fh, indent=2, ensure_ascii=False)
    with open(os.path.join(OUT, "guide.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"title": "Iron Chests", "start": "index.md"}, fh, indent=1)
    print(len(pages), "pages")


if __name__ == "__main__":
    main()
