import os

# v3: cat grievance made concrete (litter box) for a sharper final twist.
LINE = "I held your crooked star and forty ornaments all night while my water bowl sat empty, and now the cat is treating my skirt like a litter box—Merry Christmas, apparently."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
