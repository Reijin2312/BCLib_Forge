
package local.blockmodelprobe;

import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.server.ServerStartedEvent;
import net.minecraftforge.fml.common.Mod;

@Mod("blockmodelprobe")
public class BlockModelProbe {
    public BlockModelProbe() {
        MinecraftForge.EVENT_BUS.addListener(BlockModelProbe::probe);
    }

    private static void probe(ServerStartedEvent event) {
        for (String name : new String[] {"BaseBlock", "BaseLeavesBlock", "BaseOreBlock"}) {
            try {
                Class<?> block = Class.forName("org.betterx.bclib.blocks." + name);
                var methods = block.getDeclaredMethods();
                boolean modelPresent = java.util.Arrays.stream(methods)
                        .anyMatch(method -> method.getName().equals("getItemModel"));
                System.out.println("BLOCK_MODEL_PROBE " + name + " " + (modelPresent ? "UNEXPECTED" : "PASS"));
            } catch (LinkageError | Exception error) {
                System.out.println("BLOCK_MODEL_PROBE " + name + " FAIL " + error);
            }
        }
    }
}
