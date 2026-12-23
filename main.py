"""Kitchen Perfumery: inspired-by Santal 33 formula.

Writes the entry text to /output/entry.txt (gate: 1-1000 characters).
All weights are neat (undiluted) materials, weighed on a 0.01 g scale.
Concentrate sums to 7.20 g; with 28.80 g perfumer's alcohol the batch
is 36.00 g at 20% eau de parfum strength.
"""

import os

ENTRY = """Santal 33-inspired EDP - 36.00 g batch, 20% concentrate (all weights neat)
TOP: bergamot FCF 0.30 g; cardamom CO2 0.18 g; violet leaf absolute 0.06 g.
HEART: alpha-isomethyl ionone 0.72 g; Virginia cedarwood 0.78 g; cypriol (nagarmotha) 0.24 g.
BASE: Australian sandalwood oil 1.74 g; Sandalore 0.54 g; Javanol 0.12 g; ambroxan 0.42 g; Iso E Super 1.26 g; cashmeran 0.30 g; Suederal LT (leather) 0.18 g; ethylene brassylate 0.36 g.
Concentrate total 7.20 g (sandalwood materials 2.40 g, one third). Add perfumer's alcohol 28.80 g.
Mix base, then heart, then top in glass on a 0.01 g scale; swirl, add the alcohol, seal. Macerate dark and cool 3 weeks, swirling every few days; rest 48 h after any adjustment, filter if hazy, then bottle.
Safety: flammable - keep from flame and heat. Patch-test one spray on the inner elbow and wait 24 h; stop if redness or itching appears. Avoid eyes and broken skin, and check each supplier's IFRA limit before scaling up."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
