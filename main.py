import os

ENTRY = """SANTAL-INSPIRED — 10.00 g concentrate
TOP: bergamot FCF 0.40 g; cardamom oil 0.30 g; violet leaf absolute 10% in ethanol 0.20 g.
HEART: Hedione 1.20 g; Iso E Super 1.50 g; orris butter 0.15 g; cypriol oil 0.25 g.
BASE: Australian sandalwood 1.80 g; Polysantol 0.90 g; Javanol 0.60 g; Virginia cedarwood 0.80 g; ethylene brassylate 1.00 g; Ambroxan 0.40 g; Cashmeran 0.30 g; birch tar 1% in ethanol 0.20 g.
Balance: creamy sandalwood leads; cedar/cypriol = dry papyrus wood; Cashmeran/trace birch tar = soft leather-smoke; Hedione/orris/musk smooth it.
Dilute: +40.00 g perfumer's ethanol = 50.00 g at 20% (EDP).
Method: weigh base, heart, top into amber glass; stir clear, add ethanol, cap/label. Macerate 4 weeks cool/dark, shake daily week 1, then weekly. If cloudy: chill 24 h, filter, rest 48 h.
Safety: never use concentrate neat. Patch-test inside elbow, wait 24-48 h; avoid broken skin/eyes, stop if irritated. Check supplier IFRA limits; keep from flame/children.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
