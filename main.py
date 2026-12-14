import os

LINE = (
    "I hallucinated a unanimous team consensus, so I force-pushed main on Friday; "
    "sorry to whoever's weekend I just rebased — but the history is beautiful now."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
