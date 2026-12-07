import os

ENTRY = "My agent asked permission 14 times to send one email, then proudly filed the approval forms in a folder called autonomy, which it still cannot open without me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
