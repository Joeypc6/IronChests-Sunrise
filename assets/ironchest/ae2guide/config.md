---
navigation:
  title: Options
  parent: index.md
  position: 220
  icon: minecraft:writable_book
---

# Options

`config/ironchest.toml`, the Java mod's options:

- `ocelotsBlockChests` (true): a cat sitting on a chest keeps it shut.
- `transparentRenderInside` (true): the crystal chest shows its contents.
- `transparentRenderDistance` (128): how far away they are shown, in blocks.
- `transparentRenderSpin` (true): the shown stacks turn, as in the original; `false` keeps them still.
- `enableSteelChests` (true), `enableSilverChests` (false), `enableDarkSteelChests` (false), `enableNetheriteChests`
  (true): a disabled tier and its upgrades leave the creative inventory and the upgrades stop working.
- `blocklistUpgrades` ([]): upgrades that won't work, as `"IRON:GOLD"`.
