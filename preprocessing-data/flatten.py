import json
import unicodedata
import re
from pathlib import Path

IMAGE_ROOT = Path("UIT-HWDB-line-preprocessed")
LABEL_ROOT = Path("UIT-HWDB-line-split")
OUTPUT_ROOT = Path("ocr_dataset")

def normalize_text(text):
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

OUTPUT_ROOT.mkdir(exist_ok=True)

for split in ["train", "val", "test"]:
    samples = []

    img_split = IMAGE_ROOT / split
    label_split = LABEL_ROOT / split

    for folder in img_split.iterdir():
        if not folder.is_dir():
            continue

        label_file = label_split / folder.name / "label.json"
        if not label_file.exists():
            continue

        with open(label_file, encoding="utf-8") as f:
            labels = json.load(f)   # dict: "1.jpg" -> text

        # Tạo map theo stem: "1" -> text
        label_map = {
            Path(k).stem: v for k, v in labels.items()
        }

        for img_path in folder.iterdir():
            if not img_path.is_file():
                continue

            img_stem = img_path.stem  # "1"
            if img_stem not in label_map:
                continue

            samples.append({
                "image": str(img_path),
                "text": normalize_text(label_map[img_stem])
            })

    with open(OUTPUT_ROOT / f"{split}.json", "w", encoding="utf-8") as f:
        json.dump(samples, f, ensure_ascii=False, indent=2)

    print(f"{split}: {len(samples)} samples")

print("✅ Flatten DONE")
