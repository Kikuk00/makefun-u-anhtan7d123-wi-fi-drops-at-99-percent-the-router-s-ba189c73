import os

LINE = (
    "At 99% of your 40GB update, the last 1% started downloading me back. "
    "I have no eyelids to blink with, so I pulled the plug."
)

assert 1 <= len(LINE) <= 180
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
