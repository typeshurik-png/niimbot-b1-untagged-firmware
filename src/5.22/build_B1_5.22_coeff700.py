#!/usr/bin/env python3
"""Raise the established no-RFID B1 5.22 full-quality patch from 400 to 700."""

from __future__ import annotations

import hashlib
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "B1_5.22_thirdparty_fullquality.bin"
OUT = HERE / "B1_5.22_thirdparty_coeff700.bin"
BASE = 0x01010000
EXPECTED_MD5 = "9826e1c1869060ae11daaadb27c3a637"
COEFFICIENTS = [
    0x01011DEC, 0x01011DF0, 0x01011DF4, 0x01011DF8,
    0x01016538, 0x0101654C, 0x01016550, 0x01016554,
    0x01016558, 0x0101655C, 0x01016C84, 0x01016C88,
    0x01016C8C, 0x01016C90, 0x01016C94,
]


def main() -> None:
    data = SRC.read_bytes()
    assert len(data) == 120288
    digest = hashlib.md5(data).hexdigest()
    assert digest == EXPECTED_MD5, digest
    patched = bytearray(data)
    for address in COEFFICIENTS:
        offset = address - BASE
        before = struct.unpack_from("<f", data, offset)[0]
        assert before == 400.0, (hex(address), before)
        struct.pack_into("<f", patched, offset, 700.0)
    OUT.write_bytes(patched)
    print(f"Wrote {OUT}")
    print(f"Source MD5: {digest}")
    print(f"Output MD5: {hashlib.md5(patched).hexdigest()}")
    print("Changed only the 15 heat coefficients: 400.0 -> 700.0.")


if __name__ == "__main__":
    main()
