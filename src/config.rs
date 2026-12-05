//! `IronChest.preInit`'s options, in `config/IronChest.cfg`'s keys (written as `config/ironchest.toml`). Read once;
//! a missing file is written with the defaults.

use mod_api::*;
use std::sync::OnceLock;

pub(crate) struct Config {
    pub ocelots_block_chests: bool,
    pub transparent_render_inside: bool,
    pub transparent_render_distance: f64,
    /// The crystal chest's stacks turn as in Java; `false` keeps them still.
    pub transparent_render_spin: bool,
    /// `enableSteelChests`, `enableSilverChests`, `enableDarkSteelChests`, `enableNetheriteChests`.
    pub enable_steel: bool,
    pub enable_silver: bool,
    pub enable_dark_steel: bool,
    pub enable_netherite: bool,
    /// `blocklistUpgrades`: `SOURCE:TARGET` pairs of tier names an upgrade item won't do.
    pub blocklist_upgrades: Vec<String>,
}

const FILE: &str = "ironchest.toml";

const DEFAULT: &str = "\
# Iron Chests' options, as the Java mod's IronChest.cfg.
[general]
# Whether or not Ocelots should prevent opening Iron Chests when sitting on top of them.
ocelotsBlockChests = true
# Whether or not transparent chests (i.e. crystal) should display their contents.
transparentRenderInside = true
# Maximum distance from a transparent chest, after which its contents will stop being displayed.
transparentRenderDistance = 128.0
# Whether the crystal chest's stacks turn, as in Java. false keeps them still, which costs a little less with many
# crystal chests in view.
transparentRenderSpin = true
# Enables the steel chest.
enableSteelChests = true
# Enables the silver chest.
enableSilverChests = false
# Enables the dark steel chest.
enableDarkSteelChests = false
# Enables the netherite chest.
enableNetheriteChests = true
# Disallowed upgrades, e.g. [\"IRON:GOLD\"].
blocklistUpgrades = []
";

static CONFIG: OnceLock<Config> = OnceLock::new();

/// The options, read on first use with a host.
pub(crate) fn load(host: &dyn Host) -> &'static Config {
    CONFIG.get_or_init(|| parse(&read(host)))
}

/// The config file read straight from `dir/config` (load conditions run before any host exists).
pub(crate) fn read_at(dir: &std::path::Path) -> Config {
    parse(&std::fs::read_to_string(dir.join("config").join(FILE)).unwrap_or_else(|_| DEFAULT.to_owned()))
}

pub(crate) fn current_or_default() -> Option<&'static Config> {
    CONFIG.get()
}

fn current() -> Option<&'static Config> {
    CONFIG.get()
}

pub(crate) fn ocelots_block_chests() -> bool {
    current().is_none_or(|c| c.ocelots_block_chests)
}

pub(crate) fn upgrade_blocked(from: &str, to: &str) -> bool {
    current().is_some_and(|c| c.blocklist_upgrades.iter().any(|b| b == &format!("{from}:{to}")))
}

impl Config {
    /// `IronChestType.isEnabled`.
    pub fn tier_enabled(&self, name: &str) -> bool {
        match name {
            "STEEL" => self.enable_steel,
            "SILVER" => self.enable_silver,
            "DARKSTEEL" => self.enable_dark_steel,
            "NETHERITE" => self.enable_netherite,
            _ => true,
        }
    }

    /// `ChestChangerType.buildItems`: an upgrade exists when both its tiers are enabled and it isn't blocklisted.
    pub fn upgrade_enabled(&self, from: &str, to: &str) -> bool {
        self.tier_enabled(from) && self.tier_enabled(to) && !self.blocklist_upgrades.iter().any(|b| b == &format!("{from}:{to}"))
    }
}

fn read(host: &dyn Host) -> String {
    let path = host.config_dir().join(FILE);
    match std::fs::read(&path) {
        Ok(bytes) => String::from_utf8_lossy(&bytes).into_owned(),
        Err(_) => {
            let _ = std::fs::create_dir_all(host.config_dir());
            let _ = std::fs::write(&path, DEFAULT);
            DEFAULT.to_owned()
        }
    }
}

pub(crate) fn parse(text: &str) -> Config {
    let read = |key: &str| {
        text.lines().find_map(|line| {
            let (k, v) = line.split_once('=')?;
            (k.trim() == key).then(|| v.trim().to_owned())
        })
    };
    let flag = |key: &str, default: bool| read(key).and_then(|v| v.parse().ok()).unwrap_or(default);
    let list = read("blocklistUpgrades")
        .map(|v| {
            v.trim_matches(|c| c == '[' || c == ']')
                .split(',')
                .map(|s| s.trim().trim_matches('"').to_owned())
                .filter(|s| !s.is_empty())
                .collect()
        })
        .unwrap_or_default();
    Config {
        ocelots_block_chests: flag("ocelotsBlockChests", true),
        transparent_render_inside: flag("transparentRenderInside", true),
        transparent_render_spin: flag("transparentRenderSpin", true),
        transparent_render_distance: read("transparentRenderDistance").and_then(|v| v.parse().ok()).unwrap_or(128.0),
        enable_steel: flag("enableSteelChests", true),
        enable_silver: flag("enableSilverChests", false),
        enable_dark_steel: flag("enableDarkSteelChests", false),
        enable_netherite: flag("enableNetheriteChests", true),
        blocklist_upgrades: list,
    }
}

/// `book.ironchest:dirtchest9000.*` (en_US).
pub(crate) const BOOK_TITLE: &str = "How to use your DirtChest 9000!";
pub(crate) const BOOK_PAGES: [&str; 5] = [
    "Welcome to your new DirtChest 9000! We hope you will enjoy many happy years of storing your stack of dirt in our storage utility.",
    "Usage: simply insert the stack of dirt of your choice into the highly receptive slot and enjoy the great convenience of having that dirt available to you, any time you pass by this chest!",
    "We hope you have enjoyed reviewing this instruction manual, and hope you will consider using our products in future! Kind regards, The DirtChest 9000 manual writers incorporated.",
    "Warranty: This product has no warranty of any kind. Your dirt may not be stored, it may slowly leech into the environment, or alternatively, it may not do anything at all.",
    "DirtChest 9000 is kind to the environment. Please dispose of this guide book responsibly, and do not whatever you do just chuck it into some lava. We would be very sad.",
];

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn defaults_and_blocklist() {
        let c = parse(DEFAULT);
        assert!(c.ocelots_block_chests && c.transparent_render_inside);
        assert_eq!(c.transparent_render_distance, 128.0);
        assert!(c.transparent_render_spin);
        assert!(!parse("transparentRenderSpin = false").transparent_render_spin);
        assert!(c.blocklist_upgrades.is_empty());
        assert!(c.tier_enabled("STEEL") && !c.tier_enabled("SILVER") && !c.tier_enabled("DARKSTEEL") && c.tier_enabled("NETHERITE"));
        assert!(c.upgrade_enabled("IRON", "GOLD") && !c.upgrade_enabled("IRON", "SILVER"));
        let c = parse("blocklistUpgrades = [\"IRON:GOLD\", \"COPPER:IRON\"]");
        assert_eq!(c.blocklist_upgrades, vec!["IRON:GOLD".to_owned(), "COPPER:IRON".to_owned()]);
    }
}
