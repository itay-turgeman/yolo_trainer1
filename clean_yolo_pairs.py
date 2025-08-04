import os
from pathlib import Path

# ── CONFIG ───────────────────────────────────────────────
PROJECT_ROOT = Path("/Users/itay/projects/sentry")  # change if needed
IMG_DIR      = PROJECT_ROOT / "data/images"
LAB_DIR      = PROJECT_ROOT / "data/labels"
KEEP_EXT     = {".jpg", ".jpeg", ".png"}             # image extensions
DRY_RUN      = False                                 # True ➜ preview only
# ─────────────────────────────────────────────────────────

# Collect basenames present in the labels folder  (image1.txt ➜ image1)
label_stems = {p.stem for p in LAB_DIR.iterdir() if p.suffix == ".txt"}
print(f"Labels found   : {len(label_stems)}")

# Iterate over every file in images directory
removed = 0
for img_path in IMG_DIR.iterdir():
    if img_path.suffix.lower() not in KEEP_EXT:
        continue  # skip non-image files

    if img_path.stem not in label_stems:
        removed += 1
        if DRY_RUN:
            print("[DRY-RUN] would delete ->", img_path.name)
        else:
            img_path.unlink()

print(
    f"\n✅ Completed.  Removed {removed} orphan image(s). "
    f"Images remaining: {len(list(IMG_DIR.iterdir())) - removed}"
)
