from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "entry.png"
TARGET = Path("/output/entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def load_image() -> bytes:
    data = IMAGE.read_bytes()
    if not data:
        raise ValueError("entry.png is empty")
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png does not start with the PNG signature")
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is larger than 1 MiB")
    return data


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(load_image())


if __name__ == "__main__":
    main()
