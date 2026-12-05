# Parity audit: Iron Chests

**Parity: 41%** (37 of 91 rows are Same). Audited 2026-12-05.

Same 37 · Differs 10 · Missing 9 · Untested 35 · Engine-blocked 0

Original: [GTNH Iron Chests](https://github.com/GTNewHorizons/ironchest) 7.0 (Minecraft 1.7.10, commit `cee0e121`), outside the GTNH recipe overrides. Port: 7.0.0-alpha.2 on Sunrise Dev 814d486. The original has no commands and no world generation.

Evidence: the standalone in-game suite (68/69, plus a focused DirtChest retest and 6/6 save/reload) ran on the 7.0.0-alpha.1 code on Dev 814d486, Windows, 2026-12-03. Alpha.2 changes only the upgrade's lock checks. Parity counts only rows proven Same, so Untested rows count against it.

| Area | Feature | Status | Notes |
|---|---|---|---|
| Blocks | Copper Chest (45 slots) | Same | Places with its facing and holds 45 slots; in-game suite on Dev 814d486. The saved id is `ironchest:copperchest`. |
| Blocks | Iron Chest (54 slots) | Same | Places with its facing and holds 54 slots; in-game suite on Dev 814d486. |
| Blocks | Steel Chest (72 slots) | Same | Places with its facing and holds 72 slots; in-game suite on Dev 814d486. |
| Blocks | Silver Chest (72 slots) | Same | Places with its facing and holds 72 slots; in-game suite on Dev 814d486. |
| Blocks | Gold Chest (81 slots) | Same | Places with its facing and holds 81 slots; in-game suite on Dev 814d486. |
| Blocks | Diamond Chest (108 slots) | Same | Places with its facing and holds 108 slots; in-game suite on Dev 814d486. |
| Blocks | Crystal Chest (108 slots) | Same | Places with its facing and holds 108 slots; in-game suite on Dev 814d486. |
| Blocks | Obsidian Chest (108 slots) | Same | Places with its facing and holds 108 slots; in-game suite on Dev 814d486. |
| Blocks | Netherite Chest (135 slots) | Same | Places with its facing and holds 135 slots; in-game suite on Dev 814d486. |
| Blocks | Dark Steel Chest (135 slots) | Same | Places with its facing and holds 135 slots; in-game suite on Dev 814d486. |
| Blocks | DirtChest 9000 (1 slot) | Same | Places with its facing and holds one slot; in-game suite on Dev 814d486. |
| Screens | Copper screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Screens | Iron screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Screens | Steel screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Screens | Silver screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Screens | Gold screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Screens | Diamond screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Screens | Crystal screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Screens | Obsidian screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Screens | Netherite screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Screens | Dark Steel screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Screens | DirtChest 9000 screen | Same | Slot count and slot positions match the Java layout; in-game suite on Dev 814d486. |
| Upgrade items | Iron to Gold upgrade | Same | Upgrades in place, keeps contents and facing, is used up; in-game suite on Dev 814d486. |
| Upgrade items | Gold to Diamond upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Copper to Silver upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Silver to Gold upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Copper to Steel upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Steel to Gold upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Copper to Iron upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Diamond to Crystal upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Wood to Iron upgrade | Same | Upgrades in place, keeps contents and facing, is used up; in-game suite on Dev 814d486. |
| Upgrade items | Wood to Copper upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Diamond to Obsidian upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Obsidian to Netherite upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Diamond to Dark Steel upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Crystal to Dark Steel upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Obsidian to Dark Steel upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Iron to Steel upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Upgrade items | Iron to Silver upgrade | Untested | Same code path and table; this item not applied in game on Dev 814d486. |
| Mechanics | Placed chest faces the player | Same | in-game suite on Dev 814d486. |
| Mechanics | Lid opens and closes while the chest is in use | Same | Open count for all 11 chests and a closing screenshot (in-game suite on Dev 814d486); lid speed and easing in unit tests. |
| Mechanics | Chest open and close sounds | Differs | The close sound plays as soon as the last viewer leaves; Java plays it when the lid is half shut. Sounds not listened to (tests are muted). |
| Mechanics | Breaking a chest drops the chest | Same | DirtChest mined in a focused retest on Dev 814d486. |
| Mechanics | Breaking a chest scatters its contents | Untested | Handled by the game's own container drop. |
| Mechanics | Mining speed and pickaxe requirement | Untested | Declared (hardness 3, pickaxe); not timed. |
| Mechanics | 14x14x14 shape; pistons cannot move it | Untested | Declared only. |
| Mechanics | Hoppers and pipes insert items | Same | Hopper insert; in-game suite on Dev 814d486. |
| Mechanics | Hoppers and pipes extract items | Untested | Every face is declared for extraction. |
| Mechanics | Comparator output | Same | Comparator powers its wire; in-game suite on Dev 814d486 (exact levels come from the game's container formula). |
| Mechanics | Obsidian Chest is blast proof | Same | Survived TNT while an Iron Chest broke; in-game suite on Dev 814d486. |
| Mechanics | Netherite Chest is blast proof | Untested | Same declared resistance as Obsidian. |
| Mechanics | A solid block on top keeps the chest shut | Untested | In code. The suite's check could not detect an opened screen, so it is not evidence. |
| Mechanics | A sitting cat on top keeps the chest shut | Untested | In code. Same weak suite check as above. |
| Mechanics | Cats go and sit on Iron Chests | Missing | Vanilla's cat goal only picks vanilla chests. |
| Mechanics | Rotating a placed chest with a wrench | Missing | Forge's `rotateBlock` has no counterpart in the port. |
| Mechanics | Upgrade refused while the chest is open | Untested | In code. |
| Mechanics | Upgrading a trapped chest or one half of a double chest | Untested | In code. Alpha.2 adds lock checks (not in Java), tested on a locked single chest and a half-locked pair. |
| Mechanics | Upgrading keeps what a generated chest would hold | Differs | Found by reading the code, not tried: an unopened loot chest has a loot table and no items yet, and the upgrade does not carry the table over. |
| Mechanics | DirtChest accepts only dirt (hoppers) | Same | Dirt entered, cobblestone stayed out; in-game suite on Dev 814d486. |
| Mechanics | DirtChest accepts only dirt (clicks and shift-clicks) | Untested | In code. |
| Mechanics | DirtChest accepts every 1.7 dirt block | Differs | Only `minecraft:dirt`; in 1.7 coarse dirt and podzol were variants of dirt. |
| Mechanics | DirtChest gets its guide book when first placed | Same | in-game suite on Dev 814d486. |
| Mechanics | Breaking a DirtChest never drops the book | Same | Focused retest on Dev 814d486. |
| Mechanics | A dug-up DirtChest gets no new book | Untested | Seen on an older build only. |
| Mechanics | Guide book text follows the language | Differs | The book is always English. |
| Mechanics | Contents and facing survive save and reload | Same | 6/6 save and reload checks on Dev 814d486. |
| Mechanics | Multiplayer on a dedicated server | Untested | Only single-player was tested. |
| Rendering | Chest model and tier textures | Same | 11 chests captured in game on Dev 814d486. |
| Rendering | Chest items drawn as closed chests | Same | Iron, Crystal and Obsidian shown in the inventory; in-game suite on Dev 814d486. |
| Rendering | Crystal Chest shows its eight biggest stacks | Differs | Stacks with different data stay apart (Java merged them), and each shows the game's usual number of copies, not Java's. |
| Rendering | Shown items turn | Differs | Still by default; `transparentRenderSpin = true` turns them. The engine cost that led to this ([sunrise#7381](https://github.com/sunrise-org/sunrise/issues/7381)) is addressed in Dev 814d486 and has not been re-measured. |
| Rendering | A single stored stack shown larger in the middle | Untested | In code. |
| Rendering | Crystal Chest holding more than 99 of one item | Untested | Only 74 tried. |
| Recipes | Chest crafting recipes (shaped) | Untested | Data validated and loaded; nothing crafted in game. Steel, Silver and Dark Steel need ingots from other mods, as in Java. |
| Recipes | Upgrade crafting recipes (shaped) | Untested | Data validated and loaded; nothing crafted in game. |
| Interface | English names | Same | Item names shown by the game; in-game suite on Dev 814d486. |
| Interface | 20 other languages | Untested | Converted from the original files. |
| Interface | Slot-count tooltip on each chest | Untested | In code; never hovered in a test. |
| Interface | Creative inventory placement | Differs | One Iron Chests tab; Java used the Decorations and Misc tabs. |
| Config | `ocelotsSitOnChests` | Missing | Not present. |
| Config | `ocelotsBlockChests` | Differs | Found by reading the code: the file is only read once an upgrade is used or a Crystal Chest is drawn, so on a dedicated server `false` is ignored until then. |
| Config | `transparentRenderInside` | Untested | Read and applied in code. |
| Config | `transparentRenderDistance` | Differs | Accepted but has no effect; the game's own draw distance applies. |
| Config | `enableSteelChests` | Missing | Every tier is always registered. |
| Config | `enableSilverChests` | Missing | Every tier is always registered. |
| Config | `enableDarkSteelChests` | Missing | Every tier is always registered. |
| Config | `enableNetheriteChests` | Missing | Every tier is always registered. |
| Config | `blocklistUpgrades` | Differs | Blocks the upgrade's use, but keeps the item and does not remove recipes. |
| Integration | NEI support (now JEI): recipes and bookmarks on chest screens | Untested | JEI is built into Sunrise; not checked. |
| Integration | Inventory Tweaks sorting of chest screens | Missing | No counterpart in the port. |
| Integration | Remapping old 1.7 item ids | Missing | Not applicable: 1.7 worlds do not load on this version. |
