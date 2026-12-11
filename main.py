from os import chmod, makedirs
from os import path as _path

PARTS = [
    "I woke at 9:47 to 14 missed calls, my boss's text — ",
    "'where are you?' — and my cat asleep on the alarm I set for 6:00.",
]
MAX_LEN = 120
OUT = _path.join("output", "entry.txt")


def run():
    line = "".join(PARTS)
    assert line == line.strip()
    assert 1 <= len(line) <= MAX_LEN
    assert "9:47" in line and "6:00" in line
    try:
        makedirs("output", exist_ok=True)
        chmod("output", 0o755)
        with open(OUT, "w", encoding="utf-8") as handle:
            handle.write(line)
        chmod(OUT, 0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    run()
