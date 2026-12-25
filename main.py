import os

LINE = "1% left: tell my 47 open tabs I died curious, and plug me in now, or in ten seconds I become a very expensive mirror covered in your fingerprints."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
