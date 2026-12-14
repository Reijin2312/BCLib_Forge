import collections
import io
import argparse
import re
import zlib
from pathlib import Path
import nbtlib

def read_chunk(path, x, z):
    with path.open("rb") as stream:
        stream.seek(4 * ((z % 32) * 32 + x % 32))
        sector = int.from_bytes(stream.read(3), "big")
        if not sector:
            return None
        stream.seek(4096 * sector)
        length = int.from_bytes(stream.read(4), "big")
        assert stream.read(1) == b"\x02"
        return nbtlib.File.parse(io.BytesIO(zlib.decompress(stream.read(length - 1))))

def value(container, index, minimum_bits):
    palette = container["palette"]
    if len(palette) == 1:
        return palette[0]
    bits = max(minimum_bits, (len(palette) - 1).bit_length())
    per_long = 64 // bits
    return palette[(int(container["data"][index // per_long]) >> (bits * (index % per_long))) & ((1 << bits) - 1)]

expected = {
    "confluence:ash_forest": {"confluence:ash_grass_block", "confluence:ash_block"},
    "confluence:ash_wasteland": {"confluence:ash_block"},
    "betternether:bone_reef": {"betternether:mushroom_grass"},
    "biomesoplenty:crystalline_chasm": {"biomesoplenty:rose_quartz_cluster", "biomesoplenty:brimstone_fumarole",
                                       "biomesoplenty:small_rose_quartz_bud", "biomesoplenty:large_rose_quartz_bud"},
}
def main():
    parser = argparse.ArgumentParser(description="Check Nether blocks within their expected biomes")
    parser.add_argument("world", type=Path)
    parser.add_argument("locate_log", type=Path)
    args = parser.parse_args()
    log = args.locate_log.read_text(encoding="utf-8", errors="replace")
    failures = []
    for biome, blocks in expected.items():
        match = re.search(r"The nearest " + re.escape(biome) + r" is at \[(-?\d+), (-?\d+), (-?\d+)\]", log)
        if match is None:
            failures.append(f"{biome} was not located")
            continue
        x, _, z = map(int, match.groups())
        counts = count_blocks(args.world, x, z, biome, blocks)
        print(f"{biome}: {dict(counts)}", flush=True)
        if not counts or biome == "confluence:ash_forest" and not blocks.issubset(counts):
            failures.append(f"{biome} is missing expected blocks near {x}, {z}")
    if failures:
        raise SystemExit("\n".join(failures))


def count_blocks(world, x, z, biome, blocks):
    counts = collections.Counter()
    for cz in range(z//16 - 2, z//16 + 3):
        for cx in range(x//16 - 2, x//16 + 3):
            path = world / "DIM-1/region" / f"r.{cx//32}.{cz//32}.mca"
            chunk = read_chunk(path, cx, cz) if path.is_file() else None
            if chunk is None:
                continue
            for section in chunk["sections"]:
                biomes = section.get("biomes")
                states = section.get("block_states")
                if not biomes or not states or biome not in biomes["palette"]:
                    continue
                if not blocks.intersection(str(entry["Name"]) for entry in states["palette"]):
                    continue
                for i in range(4096):
                    lx, lz, ly = i & 15, (i >> 4) & 15, i >> 8
                    quart = ((ly // 4) * 4 + lz // 4) * 4 + lx // 4
                    if value(biomes, quart, 1) == biome:
                        name = str(value(states, i, 4)["Name"])
                        if name in blocks:
                            counts[name] += 1
    return counts


if __name__ == "__main__":
    main()
