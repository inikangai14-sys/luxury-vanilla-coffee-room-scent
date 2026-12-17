"""Write the vanilla-coffee room scent recipe to entry.txt (no trailing newline)."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Toast-Then-Bloom Velvet Room Scent: Coarsely crack 18 g coffee beans with a rolling pin. "
    "In a dry 1.5 L saucepan over medium-low heat, toast them with 8 g cacao nibs for 90 seconds, "
    "shaking often, until glossy and fragrant. Add 750 ml water, 1 split vanilla pod (about 3 g) "
    "with seeds scraped in, 6 g orange peel strips (no pith), 4 cracked cardamom pods, a 3 g "
    "cinnamon stick and 5 g brown sugar. Heat to 80-85°C, wispy steam only, never boiling; hold "
    "2 hours, adding 100 ml hot water every 30 minutes. Cacao bridges the co-leads: orange and "
    "cardamom lift first, creamy vanilla settles over roasted coffee, and caramel sugar warms the "
    "finish, none dominating. Cool, strain, refrigerate; reuse once within 24 hours. Never leave "
    "simmering unattended; room scent only, not for skin or drinking."
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY_TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
