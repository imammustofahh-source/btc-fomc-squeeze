"""BTC Squeezes to $49,500: write the BTC tomorrow call to entry.txt."""
import os
from pathlib import Path

ENTRY = "BTC squeezes to $49,500 tomorrow as pre-FOMC short covering hits extreme-fear positioning near $47,800. The call is dead on an hourly close below $46,500, which would reopen the December lows instead."

# Two sentences: committed direction first, exact invalidation second.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
