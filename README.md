# NIIMBOT B1 firmware for third-party labels

Custom B1 firmware images and reproducible patch scripts for printing on third-party label rolls without an RFID chip.

[Русская версия](README.ru.md)

## Compatibility

| Printer revision | Firmware | Image | Notes |
|---|---:|---|---|
| B1 HW 5.10 | 5.22 | `firmware/B1_5.22_thirdparty_coeff700.bin` | Fixed high-energy profile; prepared for the first, older B1. Confirm the device still reports HW 5.10 / FW 5.22 before flashing. |
| B1 HW 6.01 | 6.19 | `firmware/B1_6.19_thirdparty_coeff700_align_once.bin` | High-energy profile with one-shot gap alignment. Installed on seven HW 6.01 / FW 6.19 printers; a two-copy job was verified on the test unit. |

**Do not cross-flash these images.** The 5.22 image is only for B1 HW 5.10 / FW 5.22. The 6.19 image is only for B1 HW 6.01 / FW 6.19. Check both versions in the printer information screen before flashing.

## Files and checksums

| File | MD5 | SHA-256 |
|---|---|---|
| `B1_5.22_thirdparty_coeff700.bin` | `483d3a2657ff1726f907614c42c6998e` | See `SHA256SUMS` |
| `B1_6.19_thirdparty_coeff700_align_once.bin` | `4dfc397c3a78bff3a1ce3b65f5f319c1` | See `SHA256SUMS` |

The repository contains the two modified images and patch scripts. Unmodified vendor firmware images are not included. Download the exact source images yourself and verify the hashes listed in `src/README.md` before building.

## Flashing over Bluetooth

Install/use Node.js, then run the command for the exact printer version. Replace the sample printer name with the B1 name shown by the app or scanner.

```sh
npx --yes @mmote/niimblue-node flash -t ble -a "B1-DEVICE-NAME" -n 5.22 \
  -f "firmware/B1_5.22_thirdparty_coeff700.bin"
```

For HW 6.01 / FW 6.19, use `-n 6.19` and `firmware/B1_6.19_thirdparty_coeff700_align_once.bin`.

After flashing, the printer turns itself off. Turn it back on, load the label roll, and run label calibration in the NIIMBOT app before printing.

## Build and source notes

See [`src/README.md`](src/README.md) for the patch inputs, expected hashes, and rebuild steps. The 5.22 profile raises 15 heat coefficients from 400 to 700. The 6.19 profile raises the no-RFID heat multiplier and gates the added gap-seek flag so it is armed once per power cycle; the latter was verified with two copies in one job.

## Safety

These are experimental modifications for devices you own. A wrong model or firmware image can make a printer unusable. Keep an unmodified same-version image for recovery, use a charged printer, and do not install an image if the model or version differs from the compatibility table. Use at your own risk.
