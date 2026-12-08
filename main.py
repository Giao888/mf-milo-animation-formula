#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern -- scene-locked animation formula.

Writes the formula text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Deterministic: identical bytes on every run, no network, no input files.
"""
import os

FORMULA = """MILO FORMULA -- Milo the Orange Cat and the Rain Lantern.

CHARACTER LOCK, verbatim every scene: Milo, small round orange tabby, big amber eyes, pink nose, short dark-tipped tail, head as wide as body, 3D Pixar fur, red scarf. Seed 4177 + same char ref; fur, eyes, scarf, proportions fixed.

SCENES: [LOCK]+[SCENE]+[LIGHT]+[SOUND]. S1 street: finds lantern in puddle, low wide. S2 alley: lantern lights, face glows amber, push-in. S3 rooftop: rain eases, lantern hums, crane up. S4 window: glow spreads, close-up, fade out.

SOUND: rain -18dB, lantern hum 60Hz -30dB, music-box waltz 90bpm, no dialogue, one soft meow; same mix every scene.

WORKFLOW: 1) Midjourney v6, --ar 16:9 --style raw, seed 4177, char ref. 2) Runway Gen-4, 24fps, 5s, motion 3/10. 3) Topaz to 1080p. 4) Resolve: teal-orange, "Rain Glow" LUT, -16 LUFS. 5) QC scarf+eyes each cut; re-render drift.

VISUAL: blue rain vs amber lantern light every frame; eye-level, slow moves, 24fps, 16:9."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    text = FORMULA.strip() + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
