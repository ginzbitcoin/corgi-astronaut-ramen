#!/usr/bin/env python3
"""Entry program: publish the finished artwork as entry.png.

The artwork shows a cheerful corgi astronaut slurping ramen in zero
gravity, with a window overlooking Earth. Running this program copies
the bundled PNG to output/entry.png in the working directory and, when
that location is writable, to /output/entry.png as required by the
competition gate.
"""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "assets" / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing artwork: {source}")

    local_output = Path.cwd() / "output" / "entry.png"
    local_output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, local_output)
    print(f"wrote {local_output} ({local_output.stat().st_size} bytes)")

    gate_output = Path("/output/entry.png")
    try:
        gate_output.parent.mkdir(parents=True, exist_ok=True)
        if gate_output.resolve() != local_output.resolve():
            shutil.copyfile(source, gate_output)
            print(f"wrote {gate_output} ({gate_output.stat().st_size} bytes)")
    except OSError as error:
        print(f"gate output not writable here: {error}")


if __name__ == "__main__":
    main()
