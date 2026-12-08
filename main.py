#!/usr/bin/env python3
"""Scene-Locked Milo Formula: character-lock template + per-scene prompt chain.

Writes the animation formula for Milo the Orange Cat and the Rain Lantern to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./output/entry.txt when the
variable is unset). Pure Python 3.13 stdlib; no network, no absolute paths.
"""

import os
from pathlib import Path

ENTRY = """SCENE-LOCKED MILO FORMULA
TEMPLATE (swap [SHOT] only): "Milo the orange tabby, [CHAR], in [SHOT], Pixar-style 3D, amber lantern light vs blue rain, 24fps, 16:9, 1080p. Negative: extra limbs, morphing face, text."
CHAR LOCK (verbatim every scene): "small orange tabby, white chest/paws, green eyes, pink nose, striped tail curled right, 3 heads tall, round ears, red collar, brass bell."
SCENES: 1 Rainy street: Milo under an awning; rain streaks, puddle reflections. 2 Alley: Milo follows a floating glow, ears up. 3 Lantern: Milo paws the old brass lantern; it flickers on. 4 Glow: light blooms, rain turns gold; slow push-in, hold 3s.
SOUND LOCK: rain -18dB always; lantern hum 220Hz +6dB at scene 3; paw foley; piano 72bpm, same motif, no dialogue.
CHAIN: Pika 2.2 seed 30, motion 4, consistency High > Runway Gen-4 glow > Topaz upsample > DaVinci "Rain Amber", grain 8%, H.264 24fps. WORKFLOW: lock char sheet, gen scene 1, freeze seed, check tail/collar per frame, regen drift, mix sound last."""


def main() -> None:
    # Gate: the sealed scorer only accepts UTF-8 text of 1-1000 characters.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} characters; must be 1-1000")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
