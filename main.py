import os


def build_entry():
    # One-line entry: an app-store style pitch carrying the late-to-work excuse.
    hook = "LateAgain turns 'sorry I'm late' into a boss-ready alibi in one tap"
    choices = "pick your manager's mood, choose traffic, tech or pet chaos"
    excuse = (
        "My Roomba unionized overnight and barricaded the hallway "
        "demanding weekends off"
    )
    call_to_action = "so download now and be late, but legendary."
    # Keep the three-part structure (hook, choices/excuse, call to action)
    # so the single output sentence stays easy to scan and tweak.
    quoted_excuse = f"'{excuse}'"
    return f"{hook} — {choices}, and send {quoted_excuse} — {call_to_action}"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
