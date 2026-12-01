# The phone's last words at 1% battery — a farewell before it dies.
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    print("I've been at 1% for twenty minutes \u2014 longer than your last relationship lasted, and I still love you more.", file=f)
