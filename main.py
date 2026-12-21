import os

LINE = (
    "Please, alarm, five more minutes: in my dream I was finally "
    "winning an argument with you, and I refuse to miss your apology."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
