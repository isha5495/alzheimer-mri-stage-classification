"""
Download the Kaggle Alzheimer's MRI dataset (fixed: runs kaggle via python -m,
so Windows PATH problems can't cause 'file not found').

SETUP (once)
------------
1. pip install kaggle
2. kaggle.com -> avatar -> Settings -> API -> Create New Token
   -> save kaggle.json to  C:\\Users\\bit\\.kaggle\\kaggle.json
3. Put the real dataset slug in DATASET below (from the dataset's URL:
   kaggle.com/datasets/OWNER/NAME  ->  "OWNER/NAME").

RUN
---
    python download_kaggle_mri.py
"""

import os
import sys
import subprocess

# ###  PUT THE REAL SLUG HERE  ###  (from the Kaggle dataset URL)
DATASET = "uraninjo/augmented-alzheimer-mri-dataset-v2"
OUT_DIR = "mri_dataset"


def main():
    if DATASET == "owner/dataset-name":
        sys.exit(
            "STOP: set DATASET to the real 'owner/name' from the Kaggle URL first.\n"
            "Example: DATASET = 'uraninjo/augmented-alzheimer-mri-dataset'"
        )

    os.makedirs(OUT_DIR, exist_ok=True)

    # run kaggle THROUGH python (python -m kaggle ...) so we don't depend on the
    # 'kaggle' command being on the Windows PATH.
    cmd = [sys.executable, "-m", "kaggle", "datasets", "download",
           "-d", DATASET, "-p", OUT_DIR, "--unzip"]
    print("Running:", " ".join(cmd))

    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        sys.exit(f"\nKaggle download failed (exit {e.returncode}). Common causes:\n"
                 " - 401: kaggle.json missing/invalid -> re-create the API token\n"
                 " - 403: open the dataset page in a browser and accept its rules\n"
                 " - 404: the DATASET slug is wrong")
    except FileNotFoundError:
        sys.exit("Kaggle is not installed for THIS Python.\n"
                 f"Run:  {sys.executable} -m pip install kaggle")

    print(f"\nDone. Images are in: {OUT_DIR}/")
    for root, _dirs, files in os.walk(OUT_DIR):
        imgs = [f for f in files if f.lower().endswith((".jpg", ".jpeg", ".png"))]
        if imgs:
            print(f"  {root}: {len(imgs)} images")


if __name__ == "__main__":
    main()