import os

# v2: specific grievances (crooked star, empty water bowl) plus cat twist.
LINE = "I held your crooked star and forty ornaments all night while my water bowl sat empty, and now the cat is watering my skirt—Merry Christmas, apparently."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
