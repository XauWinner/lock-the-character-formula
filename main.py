#!/usr/bin/env python3
"""Lock the Character, Lock the Look: write one reusable AI video formula.

The formula keeps one original animated character (Pippa) recognizable in
every shot: identity anchors and a reference sheet, a slotted shot template
with a negative prompt, seed/reference/LoRA continuity rules, one locked
voice with dialogue timing and lip-sync, quality control and export
defaults, and a short troubleshooting checklist. A creator swaps only the
[action], [place], [line] and [expr] slots; the anchors never change.

Output: /output/entry.txt (override with ENTRY_OUTPUT for local tests),
UTF-8, 1-1000 characters, no trailing newline. Deterministic.
"""

import os
import sys
import unicodedata

MAX_CHARS = 1000

FORMULA = (
    "LOCK PIPPA: swap [action]/[place]/[line]/[expr], never anchors. "
    "1 SHEET front/side/back,6expr,4poses: adult 4-head,round brown "
    "face,amber eyes,7 freckles,copper chin bob+teal streak her-left,"
    "mustard raincoat #E8A33D,red scarf,teal boots,brass pendant. "
    "2 SHOT 'Pippa [action] in [place],[expr],locked eye-level medium,"
    "soft window light screen-left,flat 2D storybook' NEG extra "
    "fingers,face/hair/outfit drift,text/watermark,morph props. "
    "3 LOCK seed 4242;sheet=ref .85,LoRA/adapter .7 if avail;paste "
    "anchors verbatim;wardrobe/props/bg palette fixed;shots≤5s;"
    "start=sheet front,match end→start+eyeline,cut on action. "
    "4 SOUND voice ID+10s ref: warm alto,150wpm,≤12 words/5s;record "
    "[line] first;lip-sync,mouth shut paused;ambience=[place],same "
    "music motif −18dB under voice,SFX on contact. "
    "5 QC 24fps;reject flips/hands;drift→re-roll seed+1,inpaint face;"
    "denoise,2x upscale post-edit,interpolate pans only;export "
    "1920×1080 H.264 CRF18,−14LUFS. FIX drift→raise ref/LoRA,shorten;"
    "lips→re-time;flicker→lock seed."
)

# Every area the brief names must survive in the shipped text: anchors,
# shot slots, negative prompt, continuity, sound, QC/export, troubleshooting.
REQUIRED = (
    "[action]", "[place]", "[line]", "[expr]", "SHEET", "6expr", "4poses",
    "adult 4-head", "freckles", "her-left", "#E8A33D", "SHOT",
    "eye-level medium", "light", "storybook", "NEG", "seed 4242",
    "ref .85", "LoRA/adapter .7", "verbatim", "wardrobe", "shots≤5s",
    "start=sheet front", "eyeline", "cut on action", "SOUND",
    "voice ID+10s ref", "150wpm", "lip-sync", "ambience=[place]",
    "music motif", "SFX on contact", "screen-left", "record [line]",
    "QC", "reject flips/hands", "denoise",
    "2x upscale", "interpolate", "export", "CRF18", "FIX",
)


def validate(text):
    """Enforce the sealed gate exactly; raise ValueError on any breach."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be one block with no line breaks or tabs")
    if "  " in text:
        raise ValueError("entry must not contain double-space padding")
    # The shipped bytes must be valid UTF-8 inside the character gate.
    if len(text.encode("utf-8")) < len(text):
        raise ValueError("entry encoding is inconsistent")
    for ch in text:
        if unicodedata.category(ch).startswith("C"):
            raise ValueError("entry must not contain control characters")
    missing = [slot for slot in REQUIRED if slot not in text]
    if missing:
        raise ValueError(f"entry is missing required slots: {missing}")
    return text


def main():
    text = validate(FORMULA)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
