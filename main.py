import os

# v1 draft: the tree complains on Christmas morning.
LINE = "I spent 30 years rooted in Norway, only to wake on Christmas morning draped in plastic, sweating glitter, while the cat waters my skirt. Merry sap-mas."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
