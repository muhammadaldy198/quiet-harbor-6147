"""Write the one-line alarm-clock excuse note to /output/entry.txt."""

import os

LINE = (
    "Priya, my fault: Marcus threw me in the laundry at 6:30 again, "
    "so I rang from under his gym shorts until Biscuit dragged me out "
    "and got my job."
)


def main():
    line = LINE
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    assert line == line.strip()
    assert "Marcus" in line and "6:30" in line
    assert line.endswith("got my job.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
