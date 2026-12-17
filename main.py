"""The little baker presents its leaning loaf, thumbs up, flour everywhere."""

import os
import shutil
import struct

BAKER_DIR = os.path.dirname(os.path.abspath(__file__))
LOAF_PICTURE = os.path.join(BAKER_DIR, "robot.png")


def verify_loaf(path):
    """A valid entry is a 1024x1024 PNG no larger than one mebibyte."""
    byte_count = os.path.getsize(path)
    if not 0 < byte_count <= 1_048_576:
        raise ValueError(f"picture is {byte_count} bytes, outside the gate")
    with open(path, "rb") as picture:
        header = picture.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("bundled picture is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"picture is {width}x{height}, not 1024x1024")
    return byte_count


def serving_counter():
    """Use /output when the sandbox offers it, else a local folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.baker-probe"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("warm")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def serve():
    expected = verify_loaf(LOAF_PICTURE)
    destination = os.path.join(serving_counter(), "entry.png")
    shutil.copyfile(LOAF_PICTURE, destination)
    served = verify_loaf(destination)
    assert served == expected
    return destination, served


if __name__ == "__main__":
    where, size = serve()
    # Thumbs up, chef hat slipping, bubble in the crust: still proud.
    print(where, size, "bytes: one proud robot, one leaning loaf")
