"""Writes Iron Chests' content (data/ and assets/) from the GTNH 1.7.10 mod's resources in orig/.

Run from the mod folder: python tools/make_content.py

What it mirrors from the Java mod:
- IronChestType: the eleven chest tiers (size, row length, tier, materials, recipes, explosion resistance,
  model texture, block icons);
- ChestChangerType: the seventeen upgrade items and their recipes;
- GUIChest.GUI: each tier's screen texture and size (the screens themselves are drawn by the code);
- BlockIronChest: hardness 3, Material.iron (a pickaxe to drop), the 14x14x14 box, Obsidian and Netherite
  blast-proof; the DirtChest 9000's drop carries its `dirtchest` flag so no new guide book is put in;
- the 21 language files, converted to 26.3's JSON keys.
"""

import json
import os
import shutil

ID = "ironchest"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# orig/ironchest: the original mod's src/main/resources/assets/ironchest (not shipped; clone the original to regenerate).
ORIG = os.path.join(HERE, "orig", "ironchest")

# IronChestType, in ordinal order: (enum name, block id, size, row length, tier, materials, direct, up one, up two,
# resistance, model texture, icon prefix, gui texture, gui w, gui h)
TYPES = [
    ("IRON", "iron_chest", 54, 9, 2, ["iron"], None, "mGmGPGmGm", "mmmmPmmmm", 0, "ironchest", "iron", "ironcontainer", 184, 202),
    ("GOLD", "gold_chest", 81, 9, 4, ["gold"], None, "mGmGPGmGm", "mmmmPmmmm", 0, "goldchest", "gold", "goldcontainer", 184, 256),
    ("DIAMOND", "diamond_chest", 108, 12, 5, ["diamond"], None, "GGGmPmGGG", "GGGGPGmmm", 0, "diamondchest", "diamond", "diamondcontainer", 238, 256),
    ("COPPER", "copperchest", 45, 9, 1, ["copper"], None, "mmmmPmmmm", "mGmGPGmGm", 0, "copperchest", "copper", "coppercontainer", 184, 184),
    ("STEEL", "steel_chest", 72, 9, 3, ["steel"], None, "mGmGPGmGm", "mmmmPmmmm", 0, "silverchest", "silver", "silvercontainer", 184, 238),
    ("CRYSTAL", "crystal_chest", 108, 12, 5, ["glass"], "mmmmPmmmm", None, None, 0, "crystalchest", "crystal", "diamondcontainer", 238, 256),
    ("OBSIDIAN", "obsidian_chest", 108, 12, 5, ["obsidian"], "mmmmPmmmm", None, None, 1, "obsidianchest", "obsidian", "diamondcontainer", 238, 256),
    ("DIRTCHEST9000", "dirt_chest", 1, 1, -1, ["dirt"], "mmmmCmmmm", None, None, 0, "dirtchest", "dirtchest9000", "dirtcontainer", 184, 184),
    ("NETHERITE", "netherite_chest", 135, 15, 6, ["netherite"], None, "OOOmPmOOO", "OOOOPOmmm", 1, "netheritechest", "netherite", "netheritecontainer", 292, 256),
    ("DARKSTEEL", "dark_steel_chest", 135, 15, 6, ["dark_steel"], None, "OOOmPmOOO", "OOOOPOmmm", 0, "darksteelchest", "darksteel", "netheritecontainer", 292, 256),
    ("SILVER", "silver_chest", 72, 9, 3, ["silver"], None, "mGmGPGmGm", "mmmmPmmmm", 0, "silverchest", "silver", "silvercontainer", 184, 238),
]
BY_NAME = {t[0]: t for t in TYPES}

# Ore dictionary names to 26.3 ingredients (tags the port ships with vanilla's members; other mods may add theirs).
MATERIALS = {
    "iron": {"tag": "c:ingots/iron"},
    "gold": {"tag": "c:ingots/gold"},
    "diamond": {"tag": "c:gems/diamond"},
    "copper": {"tag": "c:ingots/copper"},
    "steel": {"tag": "c:ingots/steel"},
    "silver": {"tag": "c:ingots/silver"},
    "dark_steel": {"tag": "c:ingots/dark_steel"},
    "netherite": {"tag": "c:ingots/netherite"},
    "glass": {"tag": "c:glass_blocks"},
    "obsidian": {"item": "minecraft:obsidian"},
    "dirt": {"item": "minecraft:dirt"},
    "planks": {"tag": "minecraft:planks"},
}
# The tags' vanilla members (Forge's ore dictionary had them; 26.3 has no c: tags of its own).
C_TAGS = {
    "ingots/iron": ["minecraft:iron_ingot"],
    "ingots/gold": ["minecraft:gold_ingot"],
    "gems/diamond": ["minecraft:diamond"],
    "ingots/copper": ["minecraft:copper_ingot"],
    "ingots/netherite": ["minecraft:netherite_ingot"],
    "ingots/steel": [],
    "ingots/silver": [],
    "ingots/dark_steel": [],
    # Forge 1.7's blockGlass: glass and the stained glasses.
    "glass_blocks": ["minecraft:glass"] + [f"minecraft:{c}_stained_glass" for c in [
        "white", "orange", "magenta", "light_blue", "yellow", "lime", "pink", "gray", "light_gray", "cyan",
        "purple", "blue", "brown", "green", "red", "black"]],
    # chestWood (OreDictionary.registerOre("chestWood", Blocks.chest)).
    "chests/wooden": ["minecraft:chest"],
}

# ChestChangerType: (enum name, item id, source, target, texture, recipe rows)
UPGRADES = [
    ("IRONGOLD", "iron_gold_upgrade", "IRON", "GOLD", "ironGoldUpgrade", ["mmm", "msm", "mmm"]),
    ("GOLDDIAMOND", "gold_diamond_upgrade", "GOLD", "DIAMOND", "goldDiamondUpgrade", ["GGG", "msm", "GGG"]),
    ("COPPERSILVER", "copper_silver_upgrade", "COPPER", "SILVER", "copperSilverUpgrade", ["mmm", "msm", "mmm"]),
    ("SILVERGOLD", "silver_gold_upgrade", "SILVER", "GOLD", "silverGoldUpgrade", ["mGm", "GsG", "mGm"]),
    ("COPPERSTEEL", "copper_steel_upgrade", "COPPER", "STEEL", "copperSteelUpgrade", ["mmm", "msm", "mmm"]),
    ("STEELGOLD", "steel_gold_upgrade", "STEEL", "GOLD", "steelGoldUpgrade", ["mGm", "GsG", "mGm"]),
    ("COPPERIRON", "copper_iron_upgrade", "COPPER", "IRON", "copperIronUpgrade", ["mGm", "GsG", "mGm"]),
    ("DIAMONDCRYSTAL", "diamond_crystal_upgrade", "DIAMOND", "CRYSTAL", "diamondCrystalUpgrade", ["GGG", "GOG", "GGG"]),
    ("WOODIRON", "wood_iron_upgrade", "WOOD", "IRON", "woodIronUpgrade", ["mmm", "msm", "mmm"]),
    ("WOODCOPPER", "wood_copper_upgrade", "WOOD", "COPPER", "woodCopperUpgrade", ["mmm", "msm", "mmm"]),
    ("DIAMONDOBSIDIAN", "diamond_obsidian_upgrade", "DIAMOND", "OBSIDIAN", "diamondObsidianUpgrade", ["mmm", "mGm", "mmm"]),
    ("OBSIDIANNETHERITE", "obsidian_netherite_upgrade", "OBSIDIAN", "NETHERITE", "obsidianNetheriteUpgrade", ["OOO", "msm", "OOO"]),
    ("DIAMONDDARKSTEEL", "diamond_dark_steel_upgrade", "DIAMOND", "DARKSTEEL", "diamondDarkSteelUpgrade", ["OOO", "msm", "OOO"]),
    ("CRYSTALDARKSTEEL", "crystal_dark_steel_upgrade", "CRYSTAL", "DARKSTEEL", "crystalDarkSteelUpgrade", ["OOO", "msm", "OOO"]),
    ("OBSIDIANDARKSTEEL", "obsidian_dark_steel_upgrade", "OBSIDIAN", "DARKSTEEL", "obsidianDarkSteelUpgrade", ["OOO", "msm", "OOO"]),
    ("IRONSTEEL", "iron_steel_upgrade", "IRON", "STEEL", "ironSteelUpgrade", ["mGm", "GsG", "mGm"]),
    ("IRONSILVER", "iron_silver_upgrade", "IRON", "SILVER", "ironSilverUpgrade", ["mGm", "GsG", "mGm"]),
]
WOOD_MATS = ["planks"]


def write(rel, obj):
    path = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


def copy(src, rel):
    path = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    shutil.copyfile(os.path.join(ORIG, src), path)


def ing(mat):
    return dict(MATERIALS[mat])


def chest_ing(name):
    return {"item": f"{ID}:{BY_NAME[name][1]}"}


def by_tier(tier, resistance):
    """IronChestType.getRegistredChestsByTier: tier 0 is the wooden chest, below none."""
    if tier < 0:
        return []
    if tier == 0:
        return [{"tag": "c:chests/wooden"}]
    return [chest_ing(t[0]) for t in TYPES if t[4] == tier and t[9] >= resistance]


def shaped(pattern, key, result):
    used = set("".join(pattern)) - {" "}
    return {
        "type": "minecraft:crafting_shaped",
        "category": "misc",
        "key": {k: v for k, v in key.items() if k in used},
        "pattern": pattern,
        "result": {"id": result},
    }


def rows(r):
    return [r[0:3], r[3:6], r[6:9]]


def ingredient_json(i):
    return "#" + i["tag"] if "tag" in i else i["item"]


def chest_recipes():
    """IronChestType.generateRecipesForType, for every tier (the non-GTNH recipe set)."""
    out = {}
    for t in TYPES:
        name, bid, _, _, tier, mats, direct, up1, up2, res = t[:10]
        me = chest_ing(name)
        for mat in mats:
            base = {"m": ing(mat), "G": {"tag": "c:glass_blocks"}, "C": {"tag": "c:chests/wooden"}, "O": {"item": "minecraft:obsidian"}}
            n = 0

            def add(pattern, p=None):
                nonlocal n
                key = dict(base)
                if p is not None:
                    key["P"] = p
                key = {k: ingredient_json(v) for k, v in key.items()}
                suffix = "" if n == 0 else f"_{n}"
                out[f"{bid}{suffix}" if len(mats) == 1 else f"{bid}_{mat}{suffix}"] = shaped(rows(pattern), key, f"{ID}:{bid}")
                n += 1

            if direct is not None:
                cur = by_tier(tier, res - 1)
                if len(cur) > 1:
                    for c in cur:
                        if c != me:
                            add(direct, c)
                else:
                    add(direct)
            if up1 is not None:
                for p in by_tier(tier - 1, res):
                    add(up1, p)
            if up2 is not None:
                for p in by_tier(tier - 2, res):
                    add(up2, p)
    return out


def upgrade_recipes():
    """ChestChangerType.addRecipes: m the target's material, s the source's, G glass, O obsidian."""
    out = {}
    for _, iid, src, dst, _, pattern in UPGRADES:
        src_mats = WOOD_MATS if src == "WOOD" else BY_NAME[src][5]
        dst_mats = BY_NAME[dst][5]
        for sm in src_mats:
            for dm in dst_mats:
                key = {"m": ingredient_json(ing(dm)), "s": ingredient_json(ing(sm)), "G": "minecraft:glass", "O": "minecraft:obsidian"}
                out[iid] = shaped(pattern, key, f"{ID}:{iid}")
    return out


def lang_files():
    """The .lang files to 26.3's lang JSON."""
    enum_to_block = {t[0]: t[1] for t in TYPES}
    enum_to_item = {u[0]: u[1] for u in UPGRADES}
    for fname in sorted(os.listdir(os.path.join(ORIG, "lang"))):
        code = fname[:-5].lower()
        if code == "en_pt":
            code = "en_pt"
        entries = {}
        with open(os.path.join(ORIG, "lang", fname), encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n").rstrip("\r")
                if "=" not in line or line.startswith("#"):
                    continue
                k, v = line.split("=", 1)
                if k.startswith("tile.ironchest:"):
                    rest = k[len("tile.ironchest:"):]
                    enum, what = rest.split(".", 1)
                    if enum not in enum_to_block:
                        continue
                    nk = f"block.{ID}.{enum_to_block[enum]}" + ("" if what == "name" else ".tooltip")
                    entries[nk] = v
                elif k.startswith("item.ironchest:"):
                    enum = k[len("item.ironchest:"):].split(".")[0]
                    if enum in enum_to_item:
                        entries[f"item.{ID}.{enum_to_item[enum]}"] = v
                elif k.startswith("book.ironchest:dirtchest9000."):
                    entries[f"book.{ID}.dirtchest9000.{k.rsplit('.', 1)[1]}"] = v
        if code == "en_us":
            entries[f"itemGroup.{ID}.chests"] = "Iron Chests"
        yield code, entries


def main():
    for d in ["data", "assets"]:
        p = os.path.join(HERE, d)
        if os.path.isdir(p):
            shutil.rmtree(p)
    a = f"assets/{ID}"
    dt = f"data/{ID}"
    block_ids = [t[1] for t in TYPES]
    # Blocks
    for t in TYPES:
        name, bid, size, row, tier, mats, direct, up1, up2, res, model, icon, gui, gw, gh = t
        write(f"{dt}/sunrise/block/{bid}.json", {
            "template": "minecraft:beacon",
            "properties": {
                # BlockIronChest: Material.iron, setHardness(3.0F); getExplosionResistance 10000 for the blast-proof tiers.
                "hardness": 3.0,
                "explosion_resistance": 10000.0 if res >= 1 else 3.0,
                "requires_tool": True,
                "sounds": "minecraft:stone",
                "light": 0,
                "render_shape": "ENTITYBLOCK_ANIMATED",
                "occludes": False,
            },
            "state_properties": {"facing": {"type": "enum", "values": ["north", "south", "west", "east"]}},
            "default_state": {"facing": "north"},
            # setBlockBounds(0.0625F, 0F, 0.0625F, 0.9375F, 0.875F, 0.9375F)
            "shapes": {"default": [[0.0625, 0.0, 0.0625, 0.9375, 0.875, 0.9375]]},
        })
        write(f"{dt}/sunrise/menu/{bid}.json", {"slots": size, "data_slots": 0})
        # The block entity draws the chest; the model gives the breaking particles (the block's side icon).
        write(f"{a}/blockstates/{bid}.json", {"variants": {f"facing={f}": {"model": f"{ID}:block/{bid}"} for f in ["north", "south", "west", "east"]}})
        write(f"{a}/models/block/{bid}.json", {"textures": {"particle": f"{ID}:block/{icon}_side"}})
        # Vanilla's chest item transforms (template_chest), the tier's side icon as its particle.
        write(f"{a}/models/item/{bid}.json", {"parent": "minecraft:item/template_chest", "textures": {"particle": f"{ID}:block/{icon}_side"}})
        write(f"{a}/items/{bid}.json", {"model": {
            "type": "minecraft:special",
            "base": f"{ID}:item/{bid}",
            "model": {"type": f"{ID}:chest", "texture": f"{ID}:block/chest/{model}"},
        }})
        loot_entry = {"type": "minecraft:item", "name": f"{ID}:{bid}"}
        if name == "DIRTCHEST9000":
            # IronChestType.adornItemDrop: the drop says it was a placed DirtChest, so placing it again adds no book.
            loot_entry["modifier"] = [{"type": "minecraft:set_components", "components": {"minecraft:custom_data": {"dirtchest": True}}}]
        write(f"{dt}/loot_table/blocks/{bid}.json", {
            "type": "minecraft:block",
            "pools": [{"rolls": 1, "entries": [loot_entry], "condition": {"type": "minecraft:survives_explosion"}}],
            "random_sequence": f"{ID}:blocks/{bid}",
        })
        for side in ["top", "front", "side"]:
            copy(f"textures/blocks/{icon}_{side}.png", f"{a}/textures/block/{icon}_{side}.png")
        copy(f"textures/model/{model}.png", f"{a}/textures/block/chest/{model}.png")
        copy(f"textures/gui/{gui}.png", f"{a}/textures/gui/{gui}.png")
    # Upgrade items
    for _, iid, _, _, tex, _ in UPGRADES:
        # ItemChestChanger: setMaxStackSize(1)
        write(f"{dt}/sunrise/item/{iid}.json", {"template": "minecraft:stick", "max_stack_size": 1})
        write(f"{a}/models/item/{iid}.json", {"parent": "minecraft:item/generated", "textures": {"layer0": f"{ID}:item/{iid}"}})
        write(f"{a}/items/{iid}.json", {"model": {"type": "minecraft:model", "model": f"{ID}:item/{iid}"}})
        copy(f"textures/items/{tex}.png", f"{a}/textures/item/{iid}.png")
    # Creative tab: the chests (Decorations in 1.7) then the upgrades (Misc), in the Java mod's order.
    # Creative tabs: the code puts the chests in functional blocks and the upgrades in ingredients (build_creative_mode_tab_contents).
    # Recipes
    # `IronChestType.isEnabled` / `ChestChangerType.isAllowed`: each recipe loads only while its tiers are enabled
    # (the `ironchest:enabled` load condition the code registers reads config/ironchest.toml).
    names = {f"{ID}:{t[1]}": t[0] for t in TYPES}
    ups = {f"{ID}:{u[1]}": (u[2], u[3]) for u in UPGRADES}
    for rid, r in {**chest_recipes(), **upgrade_recipes()}.items():
        res = r["result"]["id"]
        if res in ups:
            conds = [{"type": "ironchest:enabled", "from": ups[res][0], "to": ups[res][1]}]
        else:
            conds = [{"type": "ironchest:enabled", "tier": names[res]}]
            conds += [{"type": "ironchest:enabled", "tier": names[v]} for v in r["key"].values() if v in names]
        write(f"{dt}/recipe/{rid}.json", {"neoforge:conditions": conds, **r})
    # Tags
    write(f"data/minecraft/tags/block/mineable/pickaxe.json", {"replace": False, "values": [f"{ID}:{b}" for b in block_ids]})
    for path, members in C_TAGS.items():
        write(f"data/c/tags/item/{path}.json", {"replace": False, "values": members})
    write(f"{dt}/tags/item/chests.json", {"replace": False, "values": [f"{ID}:{b}" for b in block_ids]})
    write(f"{dt}/tags/item/upgrades.json", {"replace": False, "values": [f"{ID}:{u[1]}" for u in UPGRADES]})
    # Lang
    for code, entries in lang_files():
        write(f"{a}/lang/{code}.json", entries)
    print(f"{len(TYPES)} chests, {len(UPGRADES)} upgrades, {len(chest_recipes()) + len(upgrade_recipes())} recipes")


if __name__ == "__main__":
    main()
    # The guide lives under assets/ too: write it again.
    import runpy
    runpy.run_path(os.path.join(HERE, "tools", "make_guide.py"), run_name="__main__")
    # The listing icon, also GuideME Home's (assets/<ns>/icon.png).
    if os.path.exists(os.path.join(HERE, "icon.png")):
        shutil.copyfile(os.path.join(HERE, "icon.png"), os.path.join(HERE, "assets", ID, "icon.png"))
