"""One-line McDonald's-style cheeseburger recipe entry.

Writes the single recipe line to /output/entry.txt using only the
Python standard library.
"""

from pathlib import Path

ENTRY = (
    "Steam soft plain bun, sear thin 45g beef patty 60s/side, salt, "
    "melt American cheese, 2 pickles, rehydrated diced onion, "
    "1 tsp ketchup, ½ tsp mustard; wrap 30s."
)


def main() -> None:
    # The 30-second wrap steam-melts the cheese into the soft bun,
    # the classic fast-food finish the recipe line ends on.
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
