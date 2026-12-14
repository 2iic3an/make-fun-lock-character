# Lock the Character, Lock the Look
# A reusable AI-video formula that keeps one animated character
# recognisable in every shot: a verbatim identity lock, a reference
# sheet fed to every generation, a shot template with negative
# prompts, a locked voice, and a per-frame anchor check. The lock is
# verbatim on purpose: paraphrasing identity is how characters drift.
import os

ENTRY = """1) CHARACTER LOCK - paste verbatim into every prompt: 'Milo, 8, round face, copper bob with one cowlick, green eyes, mustard raincoat, red boots, teal scarf, 3-heads-tall proportions, flat 2D storybook style, thick outlines, warm palette.'
2) REFERENCE SHEET first: front/side/back, 6 expressions, 4 poses, color swatches. Feed it as the image reference for every shot; never redescribe Milo from memory.
3) SHOT TEMPLATE: '[CHARACTER LOCK] + [action] in [place], [wide/medium/close-up], [lighting], same outfit, same proportions, consistent character design --no outfit change, hairstyle change, extra fingers, 3D, photorealistic.'
4) VOICE LOCK: one preset/cloned voice, identical pitch and speed settings, all lines recorded in one session, one subtitle font.
5) QC every frame for cowlick, scarf, boots and palette. If an anchor drifts, regenerate the shot - never fix drift by rewording the lock."""

def main():
    # The formula out, exactly as judged; no trailing explanation.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
