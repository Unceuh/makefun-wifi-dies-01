import os

LINE = "Plan B: we finally read the terms and conditions of everything we ever agreed to, which should keep us busy for the next eleven years."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
