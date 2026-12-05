#!/bin/bash
# Iron Chests parity audit in game, driven through sunrise-ctl (CTL, SOCK, SHOTS, PHASE, LANGS from the runner).
# PHASE 1: default config. 2: tests/audit-phase2.toml. 3: render distance 6 and spin. 4 and 5: crystal-chest bench
# with spin on and off. 6: tooltip probe. Each phase runs in a fresh offscreen world.
export MSYS_NO_PATHCONV=1
c(){ "$CTL" --socket "$SOCK" --timeout 90 "$@"; }
mkdir -p "$SHOTS"; WSHOTS=$(cygpath -m "$SHOTS")
pass=0; fail=0
ok(){ pass=$((pass+1)); echo "PASS $1"; }
no(){ fail=$((fail+1)); echo "FAIL $1: $(echo "$2" | head -c 300)"; }
check(){ if echo "$2" | grep -q -- "$3"; then ok "$1"; else no "$1" "$2"; fi; }
nocheck(){ if echo "$2" | grep -q -- "$3"; then no "$1" "$2"; else ok "$1"; fi; }
cmd(){ c command "$*" >/dev/null; }
say(){ c command "$*"; }
w(){ c wait $1 >/dev/null; }
shot(){ c screenshot "$WSHOTS/$PHASE-$1.png" >/dev/null; echo "  shot $1"; }
blk(){ c block $1 $2 $3; }
items(){ say "data get block $1 $2 $3 Items"; }
dropped(){ say "execute if entity @e[type=item,nbt={Item:{id:\"$1\"}}]"; }
cid(){ if [ "$1" = copper ]; then echo ironchest:copperchest; else echo "ironchest:${1}_chest"; fi; }
hand(){ cmd "item replace entity @s weapon.mainhand with $1 ${2:-1}"; w 4; c select 1 >/dev/null; }
use_on(){ cmd "tp @s $(($1)).5 $(($2)) $(($3+2)).5"; w 4; c look-at block $1 $2 $3 >/dev/null; LAST=$(c interact $1 $2 $3); w 6; }
c wait-ready >/dev/null
for k in "time set day" "gamerule advance_time false" "weather clear" "difficulty peaceful" "effect give @s minecraft:instant_health 1 10" "gamemode creative"; do cmd "$k"; done
cmd "forceload add -10 -10 60 30"; c tp 20 105 10 >/dev/null; w 60
cmd "fill -6 99 -6 50 99 26 minecraft:stone"; cmd "fill -6 100 -6 50 110 26 minecraft:air"; w 10

tabs(){ # $1 tab x index, $2 top|bottom, $3 name
  cmd "gamemode creative"; c open-inventory >/dev/null; w 10
  local g=$(c ui | grep -o '"gui_size":\[[0-9.]*,[0-9.]*' | grep -o '[0-9.]*,[0-9.]*')
  local gw=${g%%.*}; local gh=$(echo $g | cut -d, -f2); gh=${gh%%.*}
  local left=$(( (gw-195)/2 )) top=$(( (gh-136)/2 ))
  local y=$(( top-14 )); [ "$2" = bottom ] && y=$(( top+136+14 ))
  c click-at $(( left + 28*$1 + 13 )) $y >/dev/null; w 6
  for k in 1 2 3 4 5 6; do c scroll-at $(( left + 90 )) $(( top + 60 )) -10 >/dev/null; done; w 4
  c ui | python -c "import sys,json; print(json.dumps([w['stack']['item'] for w in json.load(sys.stdin)['widgets'] if w.get('stack') and w['id'] >= 'slot-9' and len(w['id']) == 8]))" > "$SHOTS/$PHASE-tab-$3.json"; shot tab-$3; c close >/dev/null
}

if [ "$PHASE" = 1 ]; then
echo "== upgrades (default config: silver and dark steel disabled)"
# item | source block | target block | enabled by default
X=0
while read up src dst on; do
  cmd "setblock $X 100 0 $src"; w 2
  cmd "item replace block $X 100 0 container.0 with minecraft:oak_log 7"
  cmd "item replace block $X 100 0 container.5 with minecraft:apple 3"
  hand ironchest:$up; cmd "gamemode survival"; use_on $X 100 0; c close >/dev/null; cmd "gamemode creative"
  b=$(blk $X 100 0); i=$(items $X 100 0)
  if [ "$on" = 1 ]; then
    check "$up turns $src into $dst" "$b" "\"$dst"; check "$up keeps contents" "$i" "oak_log"; check "$up keeps slot 5" "$i" "apple"
    nocheck "$up is used up" "$(c inventory)" "ironchest:$up"
  else
    check "$up does nothing while its tier is disabled" "$b" "\"${src%%[*}"
  fi
  X=$((X+2))
done <<'T'
iron_gold_upgrade ironchest:iron_chest[facing=south] ironchest:gold_chest 1
gold_diamond_upgrade ironchest:gold_chest[facing=south] ironchest:diamond_chest 1
copper_silver_upgrade ironchest:copperchest[facing=south] ironchest:silver_chest 0
silver_gold_upgrade ironchest:silver_chest[facing=south] ironchest:gold_chest 0
copper_steel_upgrade ironchest:copperchest[facing=south] ironchest:steel_chest 1
steel_gold_upgrade ironchest:steel_chest[facing=south] ironchest:gold_chest 1
copper_iron_upgrade ironchest:copperchest[facing=south] ironchest:iron_chest 1
diamond_crystal_upgrade ironchest:diamond_chest[facing=south] ironchest:crystal_chest 1
wood_iron_upgrade minecraft:chest[facing=south] ironchest:iron_chest 1
wood_copper_upgrade minecraft:trapped_chest[facing=south] ironchest:copperchest 1
diamond_obsidian_upgrade ironchest:diamond_chest[facing=south] ironchest:obsidian_chest 1
obsidian_netherite_upgrade ironchest:obsidian_chest[facing=south] ironchest:netherite_chest 1
diamond_dark_steel_upgrade ironchest:diamond_chest[facing=south] ironchest:dark_steel_chest 0
crystal_dark_steel_upgrade ironchest:crystal_chest[facing=south] ironchest:dark_steel_chest 0
obsidian_dark_steel_upgrade ironchest:obsidian_chest[facing=south] ironchest:dark_steel_chest 0
iron_steel_upgrade ironchest:iron_chest[facing=south] ironchest:steel_chest 1
iron_silver_upgrade ironchest:iron_chest[facing=south] ironchest:silver_chest 0
T
cmd "fill -2 100 -2 40 101 2 minecraft:air"

echo "== upgrading a generated chest that was never opened keeps its loot"
cmd "setblock 0 100 4 minecraft:chest[facing=south]"
cmd "data merge block 0 100 4 {LootTable:\"minecraft:chests/simple_dungeon\",LootTableSeed:7L}"
hand ironchest:wood_iron_upgrade; cmd "gamemode survival"; use_on 0 100 4; c close >/dev/null; cmd "gamemode creative"
echo "  interact: $(echo $LAST | head -c 300)"; echo "  held: $(c inventory | head -c 200)"
check "loot chest became an iron chest" "$(blk 0 100 4)" '"ironchest:iron_chest'
check "its loot is inside" "$(items 0 100 4)" "Slot"

echo "== a trapped double chest half upgrades alone"
cmd "setblock 4 100 4 minecraft:chest[facing=south,type=left]"; cmd "setblock 3 100 4 minecraft:chest[facing=south,type=right]"
cmd "item replace block 4 100 4 container.0 with minecraft:oak_log 2"
hand ironchest:wood_iron_upgrade; cmd "gamemode survival"; use_on 4 100 4; c close >/dev/null; cmd "gamemode creative"
check "the half became an iron chest" "$(blk 4 100 4)" '"ironchest:iron_chest'
check "the other half is a single chest now" "$(blk 3 100 4)" "type=single"

echo "== crafting (a crafter crafts the Java recipes)"
craft(){ # result, then 9 ingredients (- for empty)
  local want=$1; shift; cmd "setblock 30 100 10 minecraft:air"; cmd "setblock 30 100 10 minecraft:crafter[orientation=up_north]"
  local i=0; for g in "$@"; do [ "$g" != - ] && cmd "item replace block 30 100 10 container.$i with $g"; i=$((i+1)); done
  cmd "kill @e[type=item]"; cmd "setblock 30 99 10 minecraft:redstone_block"; w 10; cmd "setblock 30 99 10 minecraft:stone"; w 4
  check "crafts $want" "$(dropped $want)" "Test passed"
}
I=minecraft:iron_ingot; G=minecraft:glass; C=minecraft:copper_ingot; O=minecraft:obsidian; D=minecraft:diamond; A=minecraft:gold_ingot
craft ironchest:copperchest $C $C $C $C minecraft:chest $C $C $C $C
echo "  the same grid made vanilla copper chest: $(dropped minecraft:copper_chest | head -c 80)"
craft ironchest:iron_chest $I $I $I $I minecraft:chest $I $I $I $I
craft ironchest:iron_chest $I $G $I $G ironchest:copperchest $G $I $G $I
craft ironchest:diamond_chest $G $G $G $D ironchest:gold_chest $D $G $G $G
craft ironchest:crystal_chest $G $G $G $G ironchest:diamond_chest $G $G $G $G
craft ironchest:obsidian_chest $O $O $O $O ironchest:diamond_chest $O $O $O $O
craft ironchest:netherite_chest $O $O $O minecraft:netherite_ingot ironchest:obsidian_chest minecraft:netherite_ingot $O $O $O
craft ironchest:dirt_chest minecraft:dirt minecraft:dirt minecraft:dirt minecraft:dirt minecraft:chest minecraft:dirt minecraft:dirt minecraft:dirt minecraft:dirt
craft ironchest:iron_gold_upgrade $A $A $A $A $I $A $A $A $A
craft ironchest:wood_iron_upgrade $I $I $I $I minecraft:oak_planks $I $I $I $I
craft ironchest:diamond_crystal_upgrade $G $G $G $G $O $G $G $G $G

echo "== breaking: contents scatter, a pickaxe is needed, speed of a hardness-3 block"
cmd "setblock 10 100 4 ironchest:iron_chest[facing=south]"; cmd "item replace block 10 100 4 container.40 with minecraft:oak_log 9"
cmd "kill @e[type=item]"; cmd "setblock 10 100 4 minecraft:air destroy"; w 5
check "contents dropped" "$(dropped minecraft:oak_log)" "Test passed"
check "the chest dropped" "$(dropped ironchest:iron_chest)" "Test passed"
cmd "kill @e[type=item]"; cmd "gamemode survival"; cmd "clear @s"
cmd "setblock 12 100 4 ironchest:gold_chest[facing=south]"; cmd "tp @s 12.5 100 6.5"; w 4; c look-at block 12 100 4 >/dev/null
w 4; r=$(c break 12 100 4 --timeout 30); check "no drop by hand" "$r" '"drops": *{}'
hand minecraft:iron_pickaxe; cmd "tp @s 12.5 100 6.5"; w 4; c look-at block 12 100 4 >/dev/null
cmd "setblock 12 100 4 ironchest:gold_chest[facing=south]"; w 4; t1=$(c break 12 100 4 --timeout 30)
check "a pickaxe drops it" "$t1" "ironchest:gold_chest"
cmd "setblock 12 100 4 minecraft:gold_ore"; w 4; hand minecraft:iron_pickaxe; cmd "tp @s 12.5 100 6.5"; w 4; c look-at block 12 100 4 >/dev/null; t2=$(c break 12 100 4 --timeout 30)
k1=$(echo "$t1" | grep -o '"ticks": *[0-9]*'); k2=$(echo "$t2" | grep -o '"ticks": *[0-9]*')
[ "$k1" = "$k2" ] && ok "mines as fast as gold ore (hardness 3): $k1" || no "mining time" "chest $k1 gold ore $k2"
cmd "gamemode creative"

echo "== shape and pistons"
cmd "setblock 16 100 4 ironchest:iron_chest[facing=south]"; c tp 16.5 103 4.5 >/dev/null; c look 0 90 >/dev/null; w 4
check "the top is 14 pixels up" "$(c looking-at)" '100.875'
c tp 16.5 100 7.5 >/dev/null; c look-at 16.5 100.3 4.5 >/dev/null; w 4
check "the front is 1 pixel in" "$(c looking-at)" '4.9375'
cmd "setblock 16 100 6 minecraft:piston[facing=north]"; cmd "setblock 16 100 7 minecraft:redstone_block"; w 6
check "a piston can't move it" "$(blk 16 100 4)" '"ironchest:iron_chest'
cmd "fill 16 100 5 16 100 7 minecraft:air"

echo "== hoppers take out, comparator levels"
cmd "setblock 18 101 4 ironchest:iron_chest[facing=south]"; cmd "setblock 18 100 4 minecraft:hopper[facing=down]"
cmd "item replace block 18 101 4 container.20 with minecraft:oak_log 3"; w 40
check "a hopper below pulls items out" "$(items 18 100 4)" "oak_log"
cmd "setblock 20 100 4 ironchest:dirt_chest[facing=south]"; cmd "item replace block 20 100 4 container.0 with minecraft:dirt 64"
cmd "setblock 20 100 5 minecraft:comparator[facing=north]"; cmd "setblock 20 100 6 minecraft:redstone_wire"; w 8
check "a full DirtChest gives 15" "$(blk 20 100 6)" "power=15"
cmd "fill 18 100 4 20 101 6 minecraft:air"

echo "== explosions"
cmd "setblock 24 100 4 ironchest:netherite_chest[facing=south]"; cmd "summon minecraft:tnt 24.5 101 4.5 {fuse:1}"; w 20
check "Netherite Chest survives TNT" "$(blk 24 100 4)" '"ironchest:netherite_chest'

echo "== blocked opening (solid block, sitting cat) — the screen stays the game's"
cmd "gamemode survival"; cmd "setblock 26 100 4 ironchest:iron_chest[facing=south]"; cmd "setblock 26 101 4 minecraft:stone"
c interact 26 100 4 >/dev/null; w 6; s1=$(c screen | head -c 120); check "solid block: no screen" "$s1" '"screen": *"playing"'
check "solid block: lid shut" "$(say "data get block 26 100 4 open")" "0b\|Found no"
c close >/dev/null; cmd "setblock 26 101 4 minecraft:air"
cmd "summon minecraft:cat 26.5 101 4.5 {Sitting:1b,NoAI:1b,Owner:[I;1,2,3,4]}"; w 5
c tp 26.5 100 6.5 >/dev/null; c look-at block 26 100 4 >/dev/null; c interact 26 100 4 >/dev/null; w 6
check "sitting cat: no screen" "$(c screen | head -c 120)" '"screen": *"playing"'
c close >/dev/null; cmd "tp @e[type=minecraft:cat] 26.5 -80 4.5"; cmd "kill @e[type=minecraft:cat]"; w 40
c interact 26 100 4 >/dev/null; w 6; check "without the cat it opens" "$(c screen | head -c 200)" 'container\|ironchest'
c close >/dev/null

echo "== DirtChest by clicks: dirt, coarse dirt and podzol in, cobblestone out"
cmd "setblock 28 100 4 ironchest:dirt_chest[facing=south]"; cmd "clear @s"
for it in minecraft:cobblestone minecraft:coarse_dirt; do
  cmd "item replace block 28 100 4 container.0 with minecraft:air"; cmd "item replace entity @s hotbar.0 with $it 5"; w 4
  c tp 28.5 100 6.5 >/dev/null; c look-at block 28 100 4 >/dev/null; c interact 28 100 4 >/dev/null; w 8
  c click-slot 0 shift >/dev/null; w 4; c close >/dev/null; w 2
  r=$(items 28 100 4)
  if [ $it = minecraft:cobblestone ]; then nocheck "shift-click: cobblestone stays out" "$r" cobblestone; else check "shift-click: coarse dirt goes in" "$r" coarse_dirt; fi
done
cmd "item replace block 28 100 4 container.0 with minecraft:air"; cmd "item replace entity @s hotbar.0 with minecraft:podzol 5"; w 4
c interact 28 100 4 >/dev/null; w 8; c click-slot 0 >/dev/null; w 2; c click-slot 300 >/dev/null; w 4; c close >/dev/null
check "click: podzol goes in" "$(items 28 100 4)" podzol
cmd "item replace entity @s hotbar.0 with minecraft:cobblestone 5"; cmd "item replace block 28 100 4 container.0 with minecraft:air"; w 4
c interact 28 100 4 >/dev/null; w 8; c click-slot 0 >/dev/null; w 2; c click-slot 300 >/dev/null; w 4; c close >/dev/null
nocheck "click: cobblestone stays out" "$(items 28 100 4)" cobblestone
cmd "gamemode creative"; cmd "clear @s"

echo "== DirtChest book: translated pages; a dug-up DirtChest gets none"
cmd "setblock 30 100 4 minecraft:air"; hand ironchest:dirt_chest; c tp 30.5 100 6.5 >/dev/null; c look-at block 30 99 4 >/dev/null
c place 30 100 4 >/dev/null; w 5
check "the book's pages are translated" "$(items 30 100 4)" "book.ironchest.dirtchest9000.page1"
cmd "gamemode survival"; hand minecraft:iron_pickaxe; c break 30 100 4 --timeout 30 >/dev/null; w 10
cmd "gamemode creative"; c tp 30.5 100.5 4.5 >/dev/null; w 20
check "picked up the dug-up DirtChest" "$(c inventory)" "dirt_chest"
c select ironchest:dirt_chest >/dev/null; c tp 30.5 100 6.5 >/dev/null; c look-at block 30 99 4 >/dev/null; c place 30 100 4 >/dev/null; w 5
check "placed again" "$(blk 30 100 4)" "dirt_chest"
nocheck "no new book" "$(items 30 100 4)" "written_book"

echo "== crystal chest: one stack in the middle, big counts, data-differing stacks merge"
cmd "setblock 34 100 4 ironchest:crystal_chest[facing=south]"
cmd "item replace block 34 100 4 container.0 with minecraft:diamond 64"; w 4
d=$(say "data get block 34 100 4 top"); check "one stack shown" "$d" "count: 64"
for s in 1 2 3; do cmd "item replace block 34 100 4 container.$s with minecraft:diamond 64"; done
cmd "item replace block 34 100 4 container.4 with minecraft:iron_pickaxe[custom_name='A']"
cmd "item replace block 34 100 4 container.5 with minecraft:iron_pickaxe"; w 4
d=$(say "data get block 34 100 4 top"); check "256 diamonds merged" "$d" "count: 256"; check "named and plain pickaxes merged" "$d" "count: 2"
c tp 34.5 101.4 6 >/dev/null; c look-at 34.5 100.4 4.5 >/dev/null; w 20; shot crystal-merged
cmd "fill 34 100 4 34 100 4 minecraft:air"; cmd "setblock 34 100 4 ironchest:crystal_chest[facing=south]"
cmd "item replace block 34 100 4 container.0 with minecraft:emerald 5"; w 20; shot crystal-single

echo "== creative tabs: chests in functional blocks, upgrades in ingredients; silver and dark steel hidden"
tabs 3 top functional; f=$(cat "$SHOTS/$PHASE-tab-functional.json")
check "functional blocks tab has the iron chest" "$f" "ironchest:iron_chest"
check "functional blocks tab has the DirtChest" "$f" "ironchest:dirt_chest"
nocheck "silver chest hidden by default" "$f" "ironchest:silver_chest"
nocheck "dark steel chest hidden by default" "$f" "ironchest:dark_steel_chest"
tabs 3 bottom ingredients; f=$(cat "$SHOTS/$PHASE-tab-ingredients.json")
check "ingredients tab has the iron to gold upgrade" "$f" "ironchest:iron_gold_upgrade"
nocheck "silver upgrades hidden by default" "$f" "ironchest:iron_silver_upgrade"
echo "== recipes of disabled tiers are not loaded"
check "netherite chest recipe loaded (enabled by default)" "$(say "recipe give @s ironchest:netherite_chest")" "Unlocked\|already"
check "obsidian to netherite upgrade recipe loaded" "$(say "recipe give @s ironchest:obsidian_netherite_upgrade")" "Unlocked\|already"
echo "== languages: the Iron Chest's name in each of the 21 language files"
cmd "gamemode creative"
for f in "$LANGS"/*.json; do
  code=$(basename $f .json); want=$(python -c "import json,sys; print(json.load(open(sys.argv[1],encoding='utf-8'))['block.ironchest.iron_chest'])" "$f")
  c options-set lang $code >/dev/null; w 10; cmd "clear @s"
  got=$(c command "give @s ironchest:iron_chest"; c messages 3)
  check "$code: $want" "$got" "$want"
done
c options-set lang en_us >/dev/null
echo "RESULT pass=$pass fail=$fail"
fi

if [ "$PHASE" = 2 ]; then
echo "== config: every tier enabled, IRON:GOLD blocklisted"
X=0
while read up src dst; do
  cmd "setblock $X 100 0 $src"; cmd "item replace block $X 100 0 container.0 with minecraft:oak_log 7"
  hand ironchest:$up; cmd "gamemode survival"; use_on $X 100 0; c close >/dev/null; cmd "gamemode creative"
  check "$up works once enabled" "$(blk $X 100 0)" "\"$dst"; check "$up keeps contents" "$(items $X 100 0)" oak_log
  X=$((X+2))
done <<'T'
copper_silver_upgrade ironchest:copperchest[facing=south] ironchest:silver_chest
silver_gold_upgrade ironchest:silver_chest[facing=south] ironchest:gold_chest
diamond_dark_steel_upgrade ironchest:diamond_chest[facing=south] ironchest:dark_steel_chest
crystal_dark_steel_upgrade ironchest:crystal_chest[facing=south] ironchest:dark_steel_chest
obsidian_dark_steel_upgrade ironchest:obsidian_chest[facing=south] ironchest:dark_steel_chest
iron_silver_upgrade ironchest:iron_chest[facing=south] ironchest:silver_chest
T
cmd "setblock 20 100 0 ironchest:iron_chest[facing=south]"; hand ironchest:iron_gold_upgrade; cmd "gamemode survival"; use_on 20 100 0; c close >/dev/null; cmd "gamemode creative"
check "blocklisted IRON:GOLD does nothing" "$(blk 20 100 0)" '"ironchest:iron_chest'
nocheck "netherite chest recipe gone when disabled" "$(say "recipe give @s ironchest:netherite_chest")" "Unlocked\|already"
nocheck "obsidian to netherite upgrade recipe gone when disabled" "$(say "recipe give @s ironchest:obsidian_netherite_upgrade")" "Unlocked\|already"
nocheck "blocklisted iron to gold upgrade recipe not loaded" "$(say "recipe give @s ironchest:iron_gold_upgrade")" "Unlocked\|already"
check "other upgrade recipes still load" "$(say "recipe give @s ironchest:gold_diamond_upgrade")" "Unlocked\|already"
echo "== ocelotsBlockChests = false: a sitting cat doesn't block"
cmd "setblock 26 100 4 ironchest:iron_chest[facing=south]"; cmd "summon minecraft:cat 26.5 101 4.5 {Sitting:1b,NoAI:1b,Owner:[I;1,2,3,4]}"; w 5
cmd "gamemode survival"; cmd "tp @s 26.5 100 6.5"; w 6; c look-at block 26 100 4 >/dev/null; c interact 26 100 4 >/dev/null; w 6
check "opens under a sitting cat" "$(c screen | head -c 200)" 'container\|ironchest'; c close >/dev/null; cmd "gamemode creative"
echo "== transparentRenderInside = false: no stacks drawn"
cmd "setblock 34 100 4 ironchest:crystal_chest[facing=south]"; cmd "item replace block 34 100 4 container.0 with minecraft:diamond_block 64"
c tp 34.5 101.4 6 >/dev/null; c look-at 34.5 100.4 4.5 >/dev/null; w 20; shot crystal-inside-off
tabs 3 top functional; f=$(cat "$SHOTS/$PHASE-tab-functional.json")
check "silver chest shown once enabled" "$f" "ironchest:silver_chest"
tabs 3 bottom ingredients; f=$(cat "$SHOTS/$PHASE-tab-ingredients.json")
nocheck "blocklisted iron to gold upgrade hidden" "$f" "ironchest:iron_gold_upgrade"
echo "RESULT pass=$pass fail=$fail"
fi
if [ "$PHASE" = 3 ]; then
echo "== transparentRenderDistance = 6, transparentRenderSpin = true"
cmd "setblock 34 100 4 ironchest:crystal_chest[facing=south]"
for s in 0 1 2 3 4 5 6 7; do cmd "item replace block 34 100 4 container.$s with minecraft:$(echo diamond gold_ingot emerald redstone apple iron_ingot lapis_lazuli amethyst_shard | cut -d' ' -f$((s+1))) $((64 - s * 6))"; done
cmd "gamemode spectator"
c tp 34.5 101.6 7 >/dev/null; c look-at 34.5 100.4 4.5 >/dev/null; w 20; shot spin-near-a; w 15; shot spin-near-b
c tp 34.5 104 16 >/dev/null; c look-at 34.5 100.4 4.5 >/dev/null; w 20; shot far-12-blocks
echo "RESULT pass=$pass fail=$fail"
fi
if [ "$PHASE" = 4 ] || [ "$PHASE" = 5 ]; then
echo "== bench: 190 crystal chests with 8 stacks each (config: spin $([ $PHASE = 4 ] && echo on || echo off))"
cmd "gamemode spectator"; cmd "fill 20 99 20 60 99 60 minecraft:stone"; cmd "fill 20 100 20 60 106 60 minecraft:air"
cmd "forceload add 20 20 60 60"; c tp 40 108 12 >/dev/null; c look 0 35 >/dev/null; w 60
b0=$(c bench 8); echo "empty: $b0" | head -c 400; echo
for z in $(seq 22 2 58); do for x in $(seq 22 4 58); do
  cmd "setblock $x 100 $z ironchest:crystal_chest[facing=south]"
  for s in 0 1 2 3 4 5 6 7; do cmd "item replace block $x 100 $z container.$s with minecraft:$(echo diamond gold_ingot emerald redstone apple iron_ingot lapis_lazuli amethyst_shard | cut -d' ' -f$((s+1))) $((s+1))"; done
done; done
w 60; b1=$(c bench 8); echo "crystal: $b1" | head -c 400; echo; shot bench
fi
if [ "$PHASE" = 6 ]; then
echo "== tooltip: hover an Iron Chest in the inventory"
cmd "gamemode survival"; cmd "clear @s"; cmd "item replace entity @s inventory.0 with ironchest:iron_chest"; w 4
c open-inventory >/dev/null; w 8
u=$(c ui); echo "$u" | head -c 300; echo
read sx sy gw <<< $(echo "$u" | python -c "import sys,json; d=json.load(sys.stdin); w=[x for x in d['widgets'] if x['id']=='slot-9'][0]['bounds']; print(int(w[0]+8), int(w[1]+8), d['gui_size'][0])")
c click-at $sx $sy >/dev/null; w 3; c click-at $sx $sy >/dev/null; w 6; shot tooltip
c screen | head -c 400; echo
c close >/dev/null
fi
c save >/dev/null
