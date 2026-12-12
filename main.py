import os

TEXT = "Tip: your washing machine finished an hour ago, so the clothes are now officially furniture."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
