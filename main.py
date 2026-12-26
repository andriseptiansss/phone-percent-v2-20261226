import os

TEXT = "1% left. Tell my charger I waited up. Those 14 alarms for 6:30 tomorrow? Not one of them's going off."

assert 1 <= len(TEXT) <= 159, len(TEXT)

out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), TEXT)
