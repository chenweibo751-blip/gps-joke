import os

JOKE = (
    "Recalculating... while I do that, could you describe what the road "
    "looks like? Asking for a friend with 24 satellites."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 200, len(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")
    os.chmod(path, 0o644)
    print(path)


if __name__ == "__main__":
    main()
