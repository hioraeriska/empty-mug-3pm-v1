import os

TEXT = (
    "3 PM. Empty since noon. The stapler has seen things. "
    "Bring coffee, or I tell everyone what you typed and deleted at 2:47."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
