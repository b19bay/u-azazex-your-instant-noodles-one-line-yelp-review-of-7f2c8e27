import os

ENTRY = (
    "★★☆☆☆ 'Best before Oct 2026,' says my back panel. "
    "I watched 11 siblings boiled at 2 a.m., kept my date quiet 63 nights; "
    "tonight I'm the one boiling — my silence costs one look at your overdraft."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
