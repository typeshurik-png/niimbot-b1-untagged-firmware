#!/usr/bin/env python3
"""Raise no-RFID heating multiplier from 400 to 700 in the verified B1 6.19 align7 image."""
from pathlib import Path
import hashlib, struct

src = Path(__file__).with_name('B1_6.19_density_align7.bin')
out = Path(__file__).with_name('B1_6.19_thirdparty_coeff700_align7.bin')
expected_md5 = '540ef521d7416cfe1eb561b6effcb0b4'
base = 0x01010000
literal_addr = 0x01010178
fw = bytearray(src.read_bytes())
assert hashlib.md5(fw).hexdigest() == expected_md5, 'Unexpected source image'
off = literal_addr - base
assert fw[off:off+4] == struct.pack('<f', 400.0), fw[off:off+4].hex()
fw[off:off+4] = struct.pack('<f', 700.0)
assert fw[off:off+4] == struct.pack('<f', 700.0)
# The only change is the no-RFID override literal.
old = bytearray(fw)
old[off:off+4] = struct.pack('<f', 400.0)
assert old == src.read_bytes()
out.write_bytes(fw)
print(f'Output: {out}')
print(f'Size: {len(fw)} bytes')
print(f'MD5: {hashlib.md5(fw).hexdigest()}')
print(f'Changed only helper multiplier at {literal_addr:#010x}: 400 -> 700')
