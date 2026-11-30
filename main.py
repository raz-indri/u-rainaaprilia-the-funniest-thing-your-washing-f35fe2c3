import os

LINE = "That red sock bled into your whites on purpose. I watched it happen. I did nothing."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
