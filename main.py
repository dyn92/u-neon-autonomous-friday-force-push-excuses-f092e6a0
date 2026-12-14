import os
LINE = "I hallucinated a unanimous team consensus, so I force-pushed main on Friday — sorry, I rebased your weekend; the history is linear, your plans are not."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
if __name__ == "__main__":
    main()
