#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence to /output/entry.txt: the single best
real-world upgrade turning a packet of instant noodles into a
restaurant-grade bowl. Stdlib only, deterministic.
"""

import os

# Antialgorithm move: the default here is a topping — a soft egg plus
# chili oil, an "umami bomb". This entry moves away from toppings to
# technique: heat applied to the noodle block itself (dry-toasting for
# Maillard nuttiness, the way a cook toasts orzo or vermicelli) plus
# water discipline (half the water, so the starch-thickened broth clings
# instead of pooling thin). A chef recognises the trick; a food writer
# can taste it.
SENTENCE = (
    "Toast the dry noodle block in a dry pan until golden and "
    "nutty-smelling, then boil it in half the water so the starchy "
    "broth clings like a restaurant sauce."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    text = SENTENCE
    assert 1 <= len(text) <= 180, f"sentence is {len(text)} chars, must be 1-180"
    assert text.strip(), "sentence must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(path)


if __name__ == "__main__":
    main()
