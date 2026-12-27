import os

LINE = "Hire me and I'll work all night, nod at your every idea, and when I break production I'll write a very confident postmortem."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
