from pathlib import Path

line = 'Restart required: because nothing says "productivity" like closing 40 tabs you swore you\'d read, to install a fix for a bug you never met.'

def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
