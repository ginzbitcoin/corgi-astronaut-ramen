#!/usr/bin/env python3
"""Entry program: publish the finished artwork as entry.png.

The artwork shows a cheerful corgi astronaut slurping ramen in zero
gravity, with a window overlooking Earth. Running this program checks
the bundled PNG, then copies it to output/entry.png in the working
directory and, when that location is writable, to /output/entry.png
as required by the competition gate.
"""

import shutil
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)


def check_png(path: Path) -> None:
    """Fail early if the bundled artwork is not the expected PNG."""
    with path.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"not a PNG file: {path}")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(
            f"unexpected artwork size {width}x{height}, "
            f"expected {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}"
        )


def publish(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


def main() -> None:
    source = Path(__file__).resolve().parent / "assets" / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing artwork: {source}")
    check_png(source)

    local_output = Path.cwd() / "output" / "entry.png"
    publish(source, local_output)

    gate_output = Path("/output/entry.png")
    try:
        if gate_output.resolve() != local_output.resolve():
            publish(source, gate_output)
    except OSError as error:
        print(f"gate output not writable here: {error}")


if __name__ == "__main__":
    main()
