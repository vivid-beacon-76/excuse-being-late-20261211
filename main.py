import os as _os

TEXT = (
    "My Uber driver Dave took a wrong turn at 7:42, drove into a wedding, "
    "and I caught the bouquet before I caught a cab."
)
LIMIT = 120


def build():
    line = TEXT.strip()
    assert 1 <= len(line) <= LIMIT
    return line


def target():
    return _os.path.join("output", "entry.txt")


def run():
    line = build()
    try:
        _os.makedirs("output", exist_ok=True)
        with open(target(), "w", encoding="utf-8") as handle:
            handle.write(line)
        _os.chmod(target(), 0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    run()
