import os
import random
import shutil
from tqdm import tqdm

DATASET_ROOT = r"UIT_HWDB_line"
TRAIN_FOLDER = "train_data"
TEST_FOLDER  = "test_data"

OUTPUT_ROOT = "UIT-HWDB-line-split"

TRAIN_RATIO = 0.7
VAL_RATIO = 0.15
TEST_RATIO = 0.15

SEED = 42
random.seed(SEED)


print("Dataset root:", os.path.abspath(DATASET_ROOT))
if not os.path.exists(DATASET_ROOT):
    raise FileNotFoundError(f"Dataset root not found: {DATASET_ROOT}")



source_folders = []

for split in [TRAIN_FOLDER, TEST_FOLDER]:
    split_path = os.path.join(DATASET_ROOT, split)
    if not os.path.exists(split_path):
        raise FileNotFoundError(f"Missing folder: {split_path}")

    for folder in os.listdir(split_path):
        folder_path = os.path.join(split_path, folder)
        if os.path.isdir(folder_path):
            source_folders.append(folder_path)

print(f"Total folders found: {len(source_folders)}")




random.shuffle(source_folders)

num_folders = len(source_folders)
num_train = int(num_folders * TRAIN_RATIO)
num_val = int(num_folders * VAL_RATIO)

train_folders = source_folders[:num_train]
val_folders = source_folders[num_train:num_train + num_val]
test_folders = source_folders[num_train + num_val:]

print(f"Train folders: {len(train_folders)}")
print(f"Val folders:   {len(val_folders)}")
print(f"Test folders:  {len(test_folders)}")




def copy_folders(folder_list, split_name):
    dest_split = os.path.join(OUTPUT_ROOT, split_name)
    os.makedirs(dest_split, exist_ok=True)

    for folder_path in tqdm(folder_list, desc=f"Copying {split_name}"):
        folder_name = os.path.basename(folder_path)
        dest_path = os.path.join(dest_split, folder_name)
        shutil.copytree(folder_path, dest_path)

copy_folders(train_folders, "train")
copy_folders(val_folders, "val")
copy_folders(test_folders, "test")

print("Dataset split completed successfully!")
