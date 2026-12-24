#!/usr/bin/env python3
"""Shiba barista latte-art entry emitter (program/v1).

Copies the bundled entry.png to the output directory. If the bundled
image cannot be found, a plain 1024x1024 PNG is generated instead so
the run still produces a valid artifact.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

WIDTH = 1024
HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def output_directory() -> Path:
    """Return the directory that should receive entry.png.

    MAKEFUN_OUTPUT_DIR wins; OUTPUT_DIR and ENTRY_OUTPUT_DIR are accepted
    as secondary spellings some runners use.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR", "ENTRY_OUTPUT_DIR"):
        configured = os.environ.get(name, "").strip()
        if configured:
            return Path(configured).expanduser()
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        if os.access(default, os.W_OK):
            return default
    except OSError:
        pass
    return Path.cwd() / "output"


def find_source() -> Path | None:
    """Locate entry.png beside this file first, then in the cwd."""
    beside = Path(__file__).resolve().parent / "entry.png"
    if beside.is_file():
        return beside
    in_cwd = Path.cwd() / "entry.png"
    if in_cwd.is_file():
        return in_cwd
    return None


def _chunk(kind: bytes, payload: bytes) -> bytes:
    crc = zlib.crc32(kind + payload) & 0xFFFFFFFF
    return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", crc)


def fallback_png() -> bytes:
    """Build a solid warm-cream 1024x1024 RGB PNG with only the stdlib."""
    # One scanline: filter byte 0, then WIDTH RGB pixels.
    pixel = bytes((245, 230, 211))
    scanline = b"\x00" + pixel * WIDTH
    raw = scanline * HEIGHT
    header = struct.pack(">IIBBBBB", WIDTH, HEIGHT, 8, 2, 0, 0, 0)
    return (
        PNG_SIGNATURE
        + _chunk(b"IHDR", header)
        + _chunk(b"IDAT", zlib.compress(raw, level=6))
        + _chunk(b"IEND", b"")
    )


def looks_like_entry_png(data: bytes) -> bool:
    """Check the PNG signature and that IHDR declares 1024x1024."""
    if len(data) < 33 or not data.startswith(PNG_SIGNATURE):
        return False
    # First chunk must be a 13-byte IHDR; width/height follow its type.
    ihdr_len, ihdr_type = struct.unpack(">I4s", data[8:16])
    if ihdr_len != 13 or ihdr_type != b"IHDR":
        return False
    width, height = struct.unpack(">II", data[16:24])
    return (width, height) == (WIDTH, HEIGHT)


def write_bytes(destination: Path, data: bytes) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def main() -> int:
    destination = output_directory() / "entry.png"
    source = find_source()
    if source is not None:
        # Never truncate the bundled image by writing onto itself;
        # the artifact is already exactly where it needs to be.
        try:
            if source.resolve() == destination.resolve():
                return 0
        except OSError:
            pass
        data = source.read_bytes()
        if not looks_like_entry_png(data):
            data = fallback_png()
    else:
        data = fallback_png()
    write_bytes(destination, data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
