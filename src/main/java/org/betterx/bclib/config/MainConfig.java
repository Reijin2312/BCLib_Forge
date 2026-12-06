package org.betterx.bclib.config;

import org.betterx.bclib.BCLib;

public class MainConfig extends NamedPathConfig {


    public static final ConfigToken<Boolean> APPLY_PATCHES = ConfigToken.Boolean(
            true,
            "applyPatches",
            Configs.MAIN_PATCH_CATEGORY
    );

    @ConfigUI(leftPadding = 8)
    public static final ConfigToken<Boolean> REPAIR_BIOMES = DependendConfigToken.Boolean(
            false,
            "repairBiomesOnLoad",
            Configs.MAIN_PATCH_CATEGORY,
            (config) -> config.get(
                    APPLY_PATCHES)
    );

    @ConfigUI(topPadding = 8)
    public static final ConfigToken<Boolean> VERBOSE_LOGGING = ConfigToken.Boolean(
            true,
            "verbose",
            Configs.MAIN_INFO_CATEGORY
    );


    public static final ConfigToken<Boolean> WOODEN_FURNITURE =
            ConfigToken.Boolean(true, "wooden_furniture", "wooden_content");
    public static final ConfigToken<Boolean> WOODEN_UTILITY_BLOCKS =
            ConfigToken.Boolean(true, "wooden_utility_blocks", "wooden_content");

    public static final ConfigToken<Boolean> VANILLA_WOODEN_UTILITY_BLOCKS =
            ConfigToken.Boolean(true, "vanilla_wooden_utility_blocks", "wooden_content");

    public boolean woodenFurniture() {
        return get(WOODEN_FURNITURE);
    }

    public boolean woodenUtilityBlocks() {
        return get(WOODEN_UTILITY_BLOCKS);
    }

    public boolean vanillaWoodenUtilityBlocks() {
        return get(VANILLA_WOODEN_UTILITY_BLOCKS);
    }

    public MainConfig() {
        super(BCLib.MOD_ID, "main", true, true);
    }

    public boolean applyPatches() {
        return get(APPLY_PATCHES);
    }

    public boolean repairBiomes() {
        return get(REPAIR_BIOMES);
    }

    public boolean verboseLogging() {
        return get(VERBOSE_LOGGING);
    }
}
