import os

entry = """The migration finished successfully, but nobody remembers starting it, and the old database is still receiving writes."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
