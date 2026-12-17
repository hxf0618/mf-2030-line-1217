"""Write the one-line 2030 prediction to /output/entry.txt.

Format confirmed from the kit rules: a single funny, realistic line
about the world in 2030, at most 160 characters, wholesome for all ages.
The joke: the fridge gets promoted from appliance to auditor, but the
midnight cake ritual survives every upgrade.
"""

import os

# Revision: "silently judge" makes the fridge a witness, not just a lamp.
LINE = (
    "In 2030, my fridge will order the milk, audit my leftovers, "
    "and silently judge me eating cake in its light at midnight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
