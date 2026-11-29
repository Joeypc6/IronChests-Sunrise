# Iron Chests for Sunrise

Bigger chests, in tiers, for [Sunrise](https://playsunrise.net) (Minecraft Java 26.3). Each holds more than the last,
and an upgrade turns a chest into the next tier where it stands, contents and all. The crystal chest shows what's
inside.

A port of [Iron Chests](https://github.com/GTNewHorizons/ironchest) by cpw (original idea by Lishid), as played in
GregTech: New Horizons (1.7.10, version 7.0, maintained by Alkalus and the GTNH contributors), licensed GPL-3.0 like
the original. See `LICENSE` and `NOTICE`.

## How it plays

| Chest | Slots | Notes |
|---|---|---|
| Copper | 45 | |
| Iron | 54 | |
| Steel, Silver | 72 | need steel or silver ingots from another mod (`c:ingots/steel`, `c:ingots/silver`) |
| Gold | 81 | |
| Diamond | 108 | |
| Crystal | 108 | shows its eight biggest stacks inside |
| Obsidian | 108 | blast proof |
| Netherite | 135 | blast proof |
| Dark Steel | 135 | needs dark steel ingots from another mod (`c:ingots/dark_steel`) |
| DirtChest 9000! | 1 | one stack of dirt, with its own guide book |

- Every chest has the original's screen, sized to fit.
- Seventeen upgrades: use one on its chest (the wood ones on a vanilla chest) and it becomes the next tier in place,
  keeping its contents and the way it faces. Nobody may have the chest open.
- The lid opens while anyone has the chest open, with the chest's sounds. A solid block or a sitting cat on top keeps
  it shut.
- Hoppers, pipes and comparators work with every chest.
- The original's recipes.
- Options in `config/ironchest.toml`: `ocelotsBlockChests`, `transparentRenderInside`, `transparentRenderDistance`,
  `blocklistUpgrades` (as the original), and `transparentRenderSpin` (the crystal chest's stacks turn as in the
  original; off by default, as turning costs more with many crystal chests in view until sunrise-org/sunrise#7381
  is fixed).
- With the optional `guideme` library, W over a chest opens its guide page (English, German).

Differences from the original: every tier is always registered (the original's enable switches don't apply), and the
copper chest's id is `ironchest:copperchest`.

## Layout

- `src/tiers.rs`: the tier and upgrade tables (`IronChestType`, `ChestChangerType`, `GUIChest.GUI`).
- `src/chest.rs`: the block on the server: using it, the lid's open count, the crystal chest's shown stacks, the
  DirtChest's guide book.
- `src/upgrade.rs`: the upgrade items. `src/render.rs`: the chest renderer and the chests' item model.
  `src/screen.rs`: the screens. `src/config.rs`: the options.
- `tools/make_content.py` writes the blocks, menus, models, recipes, loot tables, tags and language files from the
  original's resources (put them in `orig/ironchest`); `tools/make_guide.py` writes the W guide;
  `tools/make_icon.py` renders the icon from the original's chest texture.

Build with `cargo sunrise-mod build`.
