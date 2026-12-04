import os

ENTRY = "I bet #1 at 50%, #2 at 30%, #3 at 15%, and #4 my hopes, which at 0.0001 is also the floor. The house calls this 'the chart will not move.' I call it Tuesday."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
