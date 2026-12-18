import os

# One-line entry: an app-store style pitch carrying the late-to-work excuse.
HOOK = "LateAgain turns 'sorry I'm late' into a boss-ready alibi in one tap"
CHOICES = "pick your manager's mood, choose traffic, tech or pet chaos"
EXCUSE = "My Roomba unionized overnight and barricaded the hallway demanding weekends off"
ENTRY = f"{HOOK} — {CHOICES}, and send '{EXCUSE}' — so download now and be late, but legendary."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
