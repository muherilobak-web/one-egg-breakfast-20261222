import os

ENTRY = (
    "Scatter grated Parmesan in a hot dry skillet, crack one egg onto it, "
    "cover 2 minutes on medium-low: salty, nutty, lacy amber frico "
    "shatters around silky white and jammy yolk."
)


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
