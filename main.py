"""Write one reusable AI image formula to entry.txt.

The formula locks one face, one style and one light across scenes:
paste the two LOCK blocks verbatim into every render and change only
the named slots. Deterministic, no network, no dependencies.
"""

import os

FORMULA = """SAME FACE: LOCKs verbatim, {slots} vary.
FACE Mara Venn, 34: long oval, high cheekbones, square jaw; almond eyes 1 eye-width apart, up-tilted; thick low brows, right-tail scar; narrow nose; full lower lip, mole under left mouth corner; olive porous skin; centre-part black jaw-bob, ears out.
STYLE/LIGHT: 35mm grainy film, low contrast; teal shadow #1E3A3A, amber skin #D9A05B; soft 4300K key camera-left 45°, 10 o'clock catchlights, cool rim right, shadow right; no flash/neon/filter.
TEMPLATE [FACE]+[LIGHT], same seed/ref, {scene=bakery} {pose=3/4, chin level} {wardrobe=rust coat} {camera=85mm f/2.8} {mood=half-smile}; no: new person/plastic skin/extra fingers. New face: swap FACE only.
MARA: 1 bakery dawn/cup/rust coat 2 rainy tram/umbrella/teal coat 3 rooftop herbs/linen shirt; mole/scar/bob/left key in all.
CHECK (all pass or re-roll): mole+scar+bob, eye gap same; catchlights 10, five fingers; key left/shadow right; teal-amber grain, no neon/plastic; LOCKs exact, slots only.
"""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)

if __name__ == "__main__":
    main()
