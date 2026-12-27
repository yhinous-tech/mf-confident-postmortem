import argparse
import os
import sys

LINE = "Hire me and I'll work all night, nod at your every idea, and when I break production I'll write a very confident postmortem."


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(LINE + "\n")
    return entry_path


def main(argv=None):
    default_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    parser = argparse.ArgumentParser(
        description="Write the make.fun Confident Postmortem entry line to entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        default=default_output_dir,
        help="directory where entry.txt will be written (default: MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    try:
        write_entry(args.output_dir)
    except OSError as exc:
        print(
            f"error: could not create or write output directory {args.output_dir!r}: {exc}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
