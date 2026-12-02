#!/usr/bin/env python3
"""Gate B1 6.19 no-RFID pre-print alignment so it is armed only once per boot."""
from pathlib import Path
import hashlib, struct

HERE = Path(__file__).resolve().parent
SRC = HERE / 'B1_6.19_thirdparty_coeff700_align7.bin'
OUT = HERE / 'B1_6.19_thirdparty_coeff700_align_once.bin'
EXPECTED = '576359562b8db1321f6be7333e933d17'
BASE = 0x01010000
HELPER = 0x01010140
FALLBACK = 0x0102543E
LATCH_BASE = 0x00020634  # +7 (0x2063B) statically unused; +3 is align flag


def enc_bl(addr: int, target: int) -> bytes:
    imm32 = target - (addr + 4)
    assert imm32 % 2 == 0 and -(1 << 24) <= imm32 < (1 << 24)
    imm25 = imm32 & 0x1FFFFFF
    s = (imm25 >> 24) & 1
    i1 = (imm25 >> 23) & 1
    i2 = (imm25 >> 22) & 1
    imm10 = (imm25 >> 12) & 0x3FF
    imm11 = (imm25 >> 1) & 0x7FF
    j1 = i1 ^ s ^ 1
    j2 = i2 ^ s ^ 1
    return struct.pack('<HH', 0xF000 | (s << 10) | imm10,
                       0xD000 | (j1 << 13) | (j2 << 11) | imm11)

fw = bytearray(SRC.read_bytes())
assert hashlib.md5(fw).hexdigest() == EXPECTED
start = HELPER - BASE
old = bytes(fw[start:start+20])
# push {lr}; bl fallback; ldr r1, [pc,#16]; ldrb r2,[r1,#7]; cmp r2,#0;
# bne +4; movs r2,#1; strb r2,[r1,#7]; strb r2,[r1,#3]; pop {pc}; nop; .word base
helper = (b'\x00\xb5' + enc_bl(HELPER + 2, FALLBACK) +
          bytes.fromhex('0449 ca79 002a 02d1 0122 ca71 ca70 00bd 00bf') +
          struct.pack('<I', LATCH_BASE))
assert len(helper) == 28
assert old[:6] == b'\x00\xb5' + enc_bl(HELPER + 2, FALLBACK)
assert fw[start+28:start+32] == b'\x00'*4
fw[start:start+28] = helper
# Verify no other byte changed.
recovered = bytearray(fw)
recovered[start:start+28] = old + b'\x00'*8
assert recovered == SRC.read_bytes()
OUT.write_bytes(fw)
print(f'Wrote {OUT}')
print(f'Size {len(fw)}; MD5 {hashlib.md5(fw).hexdigest()}')
print('Only no-RFID alignment helper changed; it sets align flag once per boot.')
