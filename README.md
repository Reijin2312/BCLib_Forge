# BCLib: Before Dawn

An independently maintained port of BCLib for **Minecraft 1.20.1**.

Shared APIs for BetterEnd, BetterNether, and other BetterX mods, including biome generation, blocks, and recipes.

[Modrinth](https://modrinth.com/mod/bclib-forge) · [CurseForge](https://www.curseforge.com/minecraft/mc-mods/bclib-forge) · [Issues](https://github.com/Reijin2312/BCLib_Forge/issues)

## Supported versions

| Minecraft | Java | Forge source | Fabric source |
| --- | --- | --- | --- |
| 1.20.1 | 17 | [`main`](https://github.com/Reijin2312/BCLib_Forge/tree/main) | [`fabric-1.20.1`](https://github.com/Reijin2312/BCLib_Forge/tree/fabric-1.20.1) |

Get the file for your loader from [Modrinth](https://modrinth.com/mod/bclib-forge/versions) or [CurseForge](https://www.curseforge.com/minecraft/mc-mods/bclib-forge/files). For Quilt, choose a file that explicitly lists Quilt.

## Dependencies

- [WunderLib: Before Dawn](https://modrinth.com/mod/wunderlib-forge)

Use the Minecraft 1.20.1 build of each dependency for the same loader. Check the selected file for loader-specific dependencies.

For newer Minecraft versions, see [BCLib: New Dawn](https://github.com/Reijin2312/BCLib-New-Dawn).

## Build from source

Use Java 17 and check out the matching source branch above. Run `./gradlew build` (`gradlew.bat build` on Windows). The JAR is written to `build/libs`.

For local Forge development, the Gradle setup can pick up sibling checkouts at `../WunderLib-1.20.1`. See the selected branch’s Gradle settings.

## Credits and license

Based on [the original BCLib project](https://github.com/quiqueck/BCLib) by the BetterX team and contributors. See [LICENSE](LICENSE) for code licensing.
