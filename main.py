import os
ENTRY = "LateAgain turns 'sorry I'm late' into a boss-ready alibi in one tap — pick your manager's mood, choose traffic, tech or pet chaos, and send 'My Roomba unionized overnight and barricaded the hallway demanding weekends off' — so download now and be late, but legendary."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
