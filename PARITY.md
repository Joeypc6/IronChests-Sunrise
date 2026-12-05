# Parity audit: Iron Chests

**Parity: 88%** (80 of 91 rows are Same). Audited 2026-12-05 (third pass).

Same 80 · Differs 1 · Missing 2 · Untested 5 · Engine-blocked 3

Original: [GTNH Iron Chests](https://github.com/GTNewHorizons/ironchest) 7.0 (Minecraft 1.7.10, commit `cee0e121`), outside the GTNH recipe overrides. Port: the source after 7.0.0-alpha.2 (commit `ef126301`) on Sunrise Dev 814d486. The original has no commands and no world generation.

Evidence: in-game runs on the Windows PC against Sunrise Dev 814d486. The audit `tests/ingame-audit.sh` ran 2026-12-05 on commit `ef126301` (phase 1: 119/120, the failure is the Copper Chest recipe clash; phase 2: 20/20; phase 3: screenshots). Older rows cite the 2026-12-03 suite on 7.0.0-alpha.1 (68/69 and 6/6 save/reload). Untested rows count against parity.

| Area | Feature | Status | Notes |
|---|---|---|---|
| Blocks | Copper Chest (45 slots) | Same | Places with its facing and holds 45 slots (PC suite on 7.0.0-alpha.1 (`45319f8`); upgraded into in PC audit `tests/ingame-audit.sh`, commit `ef126301`). Its id is `ironchest:copperchest`. |
| Blocks | Iron Chest (54 slots) | Same | Places with its facing and holds 54 slots (PC suite on 7.0.0-alpha.1 (`45319f8`); upgraded into in PC audit `tests/ingame-audit.sh`, commit `ef126301`). |
| Blocks | Steel Chest (72 slots) | Same | Places with its facing and holds 72 slots (PC suite on 7.0.0-alpha.1 (`45319f8`); upgraded into in PC audit `tests/ingame-audit.sh`, commit `ef126301`). |
| Blocks | Silver Chest (72 slots) | Same | Places with its facing and holds 72 slots (PC suite on 7.0.0-alpha.1 (`45319f8`); upgraded into in PC audit `tests/ingame-audit.sh`, commit `ef126301`). |
| Blocks | Gold Chest (81 slots) | Same | Places with its facing and holds 81 slots (PC suite on 7.0.0-alpha.1 (`45319f8`); upgraded into in PC audit `tests/ingame-audit.sh`, commit `ef126301`). |
| Blocks | Diamond Chest (108 slots) | Same | Places with its facing and holds 108 slots (PC suite on 7.0.0-alpha.1 (`45319f8`); upgraded into in PC audit `tests/ingame-audit.sh`, commit `ef126301`). |
| Blocks | Crystal Chest (108 slots) | Same | Places with its facing and holds 108 slots (PC suite on 7.0.0-alpha.1 (`45319f8`); upgraded into in PC audit `tests/ingame-audit.sh`, commit `ef126301`). |
| Blocks | Obsidian Chest (108 slots) | Same | Places with its facing and holds 108 slots (PC suite on 7.0.0-alpha.1 (`45319f8`); upgraded into in PC audit `tests/ingame-audit.sh`, commit `ef126301`). |
| Blocks | Netherite Chest (135 slots) | Same | Places with its facing and holds 135 slots (PC suite on 7.0.0-alpha.1 (`45319f8`); upgraded into in PC audit `tests/ingame-audit.sh`, commit `ef126301`). |
| Blocks | Dark Steel Chest (135 slots) | Same | Places with its facing and holds 135 slots (PC suite on 7.0.0-alpha.1 (`45319f8`); upgraded into in PC audit `tests/ingame-audit.sh`, commit `ef126301`). |
| Blocks | DirtChest 9000 (1 slot) | Same | PC suite on 7.0.0-alpha.1 (`45319f8`); PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Screens | Copper screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Screens | Iron screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Screens | Steel screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Screens | Silver screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Screens | Gold screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Screens | Diamond screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Screens | Crystal screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Screens | Obsidian screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Screens | Netherite screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Screens | Dark Steel screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Screens | DirtChest 9000 screen | Same | Slot count and every slot's position match the Java layout (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Upgrade items | Iron to Gold upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Gold to Diamond upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Copper to Steel upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Steel to Gold upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Copper to Iron upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Diamond to Crystal upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Wood to Iron upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Wood to Copper upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Diamond to Obsidian upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Obsidian to Netherite upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Iron to Steel upgrade | Same | Turns the chest in place, keeps its contents and facing, is used up (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1; the wood ones on a chest and a trapped chest). |
| Upgrade items | Copper to Silver upgrade | Same | Disabled with its tier by default and does nothing, as in Java; works once the tier is enabled (PC audit `tests/ingame-audit.sh`, commit `ef126301` phases 1 and 2). |
| Upgrade items | Silver to Gold upgrade | Same | Disabled with its tier by default and does nothing, as in Java; works once the tier is enabled (PC audit `tests/ingame-audit.sh`, commit `ef126301` phases 1 and 2). |
| Upgrade items | Diamond to Dark Steel upgrade | Same | Disabled with its tier by default and does nothing, as in Java; works once the tier is enabled (PC audit `tests/ingame-audit.sh`, commit `ef126301` phases 1 and 2). |
| Upgrade items | Crystal to Dark Steel upgrade | Same | Disabled with its tier by default and does nothing, as in Java; works once the tier is enabled (PC audit `tests/ingame-audit.sh`, commit `ef126301` phases 1 and 2). |
| Upgrade items | Obsidian to Dark Steel upgrade | Same | Disabled with its tier by default and does nothing, as in Java; works once the tier is enabled (PC audit `tests/ingame-audit.sh`, commit `ef126301` phases 1 and 2). |
| Upgrade items | Iron to Silver upgrade | Same | Disabled with its tier by default and does nothing, as in Java; works once the tier is enabled (PC audit `tests/ingame-audit.sh`, commit `ef126301` phases 1 and 2). |
| Mechanics | Placed chest faces the player | Same | PC suite on 7.0.0-alpha.1 (`45319f8`). |
| Mechanics | Lid opens and closes while the chest is in use | Same | Open count for all 11 chests (PC suite on 7.0.0-alpha.1 (`45319f8`)); lid speed and easing in unit tests. |
| Mechanics | Chest open and close sounds | Untested | Open sound on opening; close sound now when the lid is half shut, as in Java. Not heard: test games are muted. |
| Mechanics | Breaking a chest drops the chest | Same | PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | Breaking a chest scatters its contents | Same | PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | Mining speed and pickaxe requirement | Same | No drop by hand; an iron pickaxe drops it in the same ticks as gold ore (hardness 3); PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | 14x14x14 shape; pistons cannot move it | Same | Top at 14/16, front 1/16 in, a piston leaves it; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | Hoppers and pipes insert items | Same | PC suite on 7.0.0-alpha.1 (`45319f8`). |
| Mechanics | Hoppers and pipes extract items | Same | A hopper below pulls items out; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | Comparator output | Same | A full DirtChest gives 15; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | Obsidian Chest is blast proof | Same | PC suite on 7.0.0-alpha.1 (`45319f8`). |
| Mechanics | Netherite Chest is blast proof | Same | Survives TNT; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | A solid block on top keeps the chest shut | Same | No screen and the lid stays shut; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | A sitting cat on top keeps the chest shut | Same | No screen; it opens once the cat is gone; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | Cats go and sit on Iron Chests | Engine-blocked | Engine-blocked: vanilla's cat goal only picks vanilla chests ([sunrise#5559](https://github.com/sunrise-org/sunrise/issues/5559)). |
| Mechanics | Turning a placed chest with a wrench (`rotateBlock`) | Engine-blocked | Engine-blocked: no call for a tool to turn a placed block ([sunrise#8077](https://github.com/sunrise-org/sunrise/issues/8077)). Structures placing a chest do turn its facing. |
| Mechanics | Upgrade refused while the chest is open | Untested | In code; needs a second player to test. |
| Mechanics | Upgrading a trapped chest or one half of a double chest | Same | The half becomes the new tier and the other half a single chest; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. Locked chests refuse upgrades (alpha.2, not in Java). |
| Mechanics | Upgrading keeps what a generated chest would hold | Same | A never-opened loot chest is filled first; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | DirtChest accepts only dirt (hoppers) | Same | PC suite on 7.0.0-alpha.1 (`45319f8`). |
| Mechanics | DirtChest accepts only dirt (clicks and shift-clicks) | Same | PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | DirtChest accepts every 1.7 dirt block | Same | Coarse dirt and podzol go in; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | DirtChest gets its guide book when first placed | Same | PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | Breaking a DirtChest never drops the book | Same | PC retest on 7.0.0-alpha.1. |
| Mechanics | A dug-up DirtChest gets no new book | Same | PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Mechanics | Guide book text follows the language | Same | The pages are translated text (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1); the title is English, as a dedicated server wrote it. |
| Mechanics | Contents and facing survive save and reload | Same | 6/6 save and reload checks (PC suite on 7.0.0-alpha.1 (`45319f8`)). |
| Mechanics | Multiplayer on a dedicated server | Untested | Only single-player was tested. |
| Rendering | Chest model and tier textures | Same | 11 chests captured in game on the PC, Dev 814d486. |
| Rendering | Chest items drawn as closed chests | Same | PC suite on 7.0.0-alpha.1 (`45319f8`). |
| Rendering | Crystal Chest shows its eight biggest stacks | Same | Merged by item and damage, biggest first; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Rendering | Shown items turn | Same | On by default again; two frames differ (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 3). 190 full crystal chests cost +1.96 ms per frame turning, +1.24 ms still. |
| Rendering | A single stored stack shown larger in the middle | Same | Screenshot, PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Rendering | Crystal Chest holding more than 99 of one item | Same | 256 diamonds shown as one stack; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Recipes | Chest crafting recipes (shaped) | Differs | All craft in a crafter except the Copper Chest: its grid is also vanilla 26.3's copper chest recipe, which wins (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1). |
| Recipes | Upgrade crafting recipes (shaped) | Same | Crafted in a crafter; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Interface | English names | Same | PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Interface | 20 other languages | Same | The Iron Chest's name in all 21 languages; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Interface | Slot-count tooltip on each chest | Untested | In code; the offscreen screenshot shows no tooltips. |
| Interface | Creative inventory placement | Same | Chests in functional blocks, upgrades in ingredients; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 1. |
| Config | `ocelotsSitOnChests` | Engine-blocked | Needs [sunrise#5559](https://github.com/sunrise-org/sunrise/issues/5559). |
| Config | `ocelotsBlockChests` | Same | `false` lets the chest open under a sitting cat; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 2. |
| Config | `transparentRenderInside` | Same | `false` hides the stacks; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 2. |
| Config | `transparentRenderDistance` | Same | 6 hides the stacks 12 blocks away; PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 3. |
| Config | `enableSteelChests` | Same | A disabled tier leaves the creative inventory, its upgrades stop working and its recipes are not loaded (load condition `ironchest:enabled`); Netherite checked both ways, silver and dark steel off by default (PC audit `tests/ingame-audit.sh`, commit `ef126301` phases 1 and 2). The items stay registered but unobtainable. |
| Config | `enableSilverChests` | Same | A disabled tier leaves the creative inventory, its upgrades stop working and its recipes are not loaded (load condition `ironchest:enabled`); Netherite checked both ways, silver and dark steel off by default (PC audit `tests/ingame-audit.sh`, commit `ef126301` phases 1 and 2). The items stay registered but unobtainable. |
| Config | `enableDarkSteelChests` | Same | A disabled tier leaves the creative inventory, its upgrades stop working and its recipes are not loaded (load condition `ironchest:enabled`); Netherite checked both ways, silver and dark steel off by default (PC audit `tests/ingame-audit.sh`, commit `ef126301` phases 1 and 2). The items stay registered but unobtainable. |
| Config | `enableNetheriteChests` | Same | A disabled tier leaves the creative inventory, its upgrades stop working and its recipes are not loaded (load condition `ironchest:enabled`); Netherite checked both ways, silver and dark steel off by default (PC audit `tests/ingame-audit.sh`, commit `ef126301` phases 1 and 2). The items stay registered but unobtainable. |
| Config | `blocklistUpgrades` | Same | The upgrade stops working, leaves the creative inventory and its recipe is not loaded; other upgrades keep theirs (PC audit `tests/ingame-audit.sh`, commit `ef126301` phase 2). |
| Integration | NEI support (now JEI): recipes and bookmarks on chest screens | Untested | JEI is built into Sunrise; not checked. |
| Integration | Inventory Tweaks sorting of chest screens | Missing | No counterpart in the port. |
| Integration | Remapping old 1.7 item ids | Missing | Not applicable: 1.7 worlds do not load on this version. |
