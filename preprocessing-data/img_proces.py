from PIL import Image
from pathlib import Path
from tqdm import tqdm

# ======================
# CONFIG
# ======================
INPUT_ROOT = "UIT-HWDB-line-split"
OUTPUT_ROOT = "UIT-HWDB-line-preprocessed"
TARGET_HEIGHT = 64

def preprocess(img_path):
    try:
        img = Image.open(img_path).convert("L")
    except:
        return None

    w, h = img.size
    scale = TARGET_HEIGHT / h
    new_w = int(w * scale)

    return img.resize((new_w, TARGET_HEIGHT), Image.LANCZOS)

# ======================
# MAIN
# ======================
for split in ["train", "val", "test"]:
    input_dir = Path(INPUT_ROOT) / split
    output_dir = Path(OUTPUT_ROOT) / split

    # 🔥 BẮT BUỘC tạo folder output
    output_dir.mkdir(parents=True, exist_ok=True)

    images = []
    for ext in ["*.png", "*.jpg", "*.jpeg"]:
        images.extend(input_dir.rglob(ext))

    print(f"{split}: found {len(images)} images")

    for img_path in tqdm(images, desc=f"Processing {split}"):
        out_path = output_dir / img_path.relative_to(input_dir)
        out_path.parent.mkdir(parents=True, exist_ok=True)

        processed = preprocess(img_path)
        if processed is None:
            continue

        processed.save(out_path)

print("✅ Image preprocessing DONE")
