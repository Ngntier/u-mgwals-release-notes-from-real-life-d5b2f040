import os

ENTRY = "v2.4.1 — Fixed snooze loop (BUG-1042): the 06:00 alarm now rings once; nine snoozes previously moved wake-up to 06:47 and breakfast to a granola bar."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
