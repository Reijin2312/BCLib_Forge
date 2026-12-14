"""Verify the block reflection checks from a dedicated Forge server run."""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    args = parser.parse_args()
    log = args.log.read_text(encoding="utf-8", errors="replace")
    if "radium" not in log.lower():
        raise AssertionError("No Radium mod found in the server log")
    for block in ("BaseBlock", "BaseLeavesBlock", "BaseOreBlock"):
        if f"BLOCK_MODEL_PROBE {block} PASS" not in log:
            raise AssertionError(f"{block} could not be inspected on a dedicated server")
    if "invalid dist DEDICATED_SERVER" in log and "renderer/block/model/BlockModel" in log:
        raise AssertionError("Sided client model errors remain in the server log")
    print("All three BCLib block types can be inspected with Radium installed")


if __name__ == "__main__":
    main()
