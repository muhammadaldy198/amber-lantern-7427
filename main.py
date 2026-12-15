"""Write the tiny-holiday entry: guest-in-your-own-house mechanism."""
import os

LINE = ("Own Doorbell Day — Ring your own doorbell, wait to be let in, "
        "then put the kettle on for your guest.")


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(line):
    if not 1 <= len(line) <= 140 or "\n" in line or not line.strip():
        raise SystemExit("entry fails the 1-140 single-line gate")
    if " — " not in line:
        raise SystemExit("entry needs a name plus a way to celebrate")
    return line


def main():
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return path


if __name__ == "__main__":
    main()
