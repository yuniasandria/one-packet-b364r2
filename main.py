"""One Packet, One Genius Upgrade -- make.fun b364r2.

Writes one vivid sentence (<=180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to the grader output directory.

Pure standard library only; no third-party imports.
"""

import os

LINE = (
    "Char the parmesan rind in a dry pan, then simmer it in the broth for "
    "five minutes: it melts to smoky, salty silk, noodles turn glossy, "
    "a fridge scrap tastes like a $16 ramen shop."
)


def main():
    text = LINE.strip()
    if not (1 <= len(text) <= 180):
        raise SystemExit("line must be 1-180 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("line must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    primary = os.path.join(out_dir, "entry.txt")
    paths = [primary, "/output/entry.txt", "entry.txt"]
    seen = set()
    written = []
    for path in paths:
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(os.path.abspath(path))
            os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            written.append(path)
        except OSError:
            # One destination may be unavailable (e.g. read-only repo dir
            # fallback or missing /output); keep trying the others.
            continue
    if not written:
        raise SystemExit("could not write entry.txt to any destination")
    # Verify the primary output round-trips byte-identically; a silent
    # partial write must fail loudly instead of shipping a corrupt entry.
    with open(primary, "rb") as f:
        if f.read() != text.encode("utf-8"):
            raise SystemExit("primary entry.txt does not match the line")
    print(text)


if __name__ == "__main__":
    main()
