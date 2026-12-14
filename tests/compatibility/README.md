# Forge 1.20.1 compatibility checks

## Confluence and Nether world generation

Install the BCLib JAR under test with BetterNether, Confluence 1.2.9, 1.2.13, or 1.2.15, the corresponding MesdagPortLib version, and Biomes O’ Plenty with TerraBlender. Use seed `31739` and the standard preset on a new test server. Pass its usual Forge launch command after `--`:

```sh
python tests/compatibility/check-biomes.py --server-dir /path/to/test-server --load-chunks \
  --find minecraft:the_nether=confluence:ash_forest \
  --find minecraft:the_nether=confluence:ash_wasteland \
  --find minecraft:the_nether=betternether:bone_reef \
  --find minecraft:the_nether=biomesoplenty:crystalline_chasm \
  -- java @forge-server-args.txt nogui
```

The server saves the generated chunks when the probe exits. Install `nbtlib` and run `python tests/compatibility/check-confluence-surfaces.py WORLD LOCATE_LOG` against the saved world and the probe log. The checker looks for ash and ash grass in Confluence's biomes, mushroom grass in Bone Reef, and BOP's placed decorations in Crystalline Chasm.

## Radium on a dedicated server

Build `radium-probe/BlockModelProbe.java` against the Forge 1.20.1 mod development classpath and package its class and `radium-probe/META-INF/mods.toml` in a fixture JAR. Put the fixture, BCLib, WunderLib and Radium Re-Reforged in an isolated dedicated server. Run `python tests/compatibility/check-radium.py /path/to/server.log` after startup. The probe reflects on the three affected block classes in the same environment as Radium's class analysis.
