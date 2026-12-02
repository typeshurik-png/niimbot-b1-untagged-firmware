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
| [`B1_5.22_thirdparty_coeff700.bin`](firmware/B1_5.22_thirdparty_coeff700.bin) | `483d3a2657ff1726f907614c42c6998e` | See `SHA256SUMS` |
| [`B1_6.19_thirdparty_coeff700_align_once.bin`](firmware/B1_6.19_thirdparty_coeff700_align_once.bin) | `4dfc397c3a78bff3a1ce3b65f5f319c1` | See `SHA256SUMS` |

The repository contains the two modified images and patch scripts. Unmodified vendor firmware images are not included. Download the exact source images yourself and verify the hashes listed in `src/README.md` before building.

## Quick install without a terminal

This method uses the NiimBlue web flasher and works from a computer or a compatible Android browser. It does not require Node.js.

### Supported devices

| Device | Recommended route |
|---|---|
| Windows 10/11 | Chrome or Edge at [niim.blue](https://niim.blue/) |
| macOS | Chrome or Edge at [niim.blue](https://niim.blue/); allow Bluetooth access if prompted |
| Linux | Chrome or Chromium at [niim.blue](https://niim.blue/); Bluetooth must be available to the browser |
| Android | Chrome at [niim.blue](https://niim.blue/); turn on Bluetooth and Location, and open the page in Chrome itself |
| iPhone / iPad | Use a computer or Android device for flashing; Safari and Chrome on iOS do not provide the standard Web Bluetooth path used here |

### Steps

1. In the NIIMBOT app, open printer information and check both the hardware and firmware versions.
2. Download only the matching image from the table above. **HW 5.10 / FW 5.22 uses the 5.22 image; HW 6.01 / FW 6.19 uses the 6.19 image. Never cross-flash.**
3. Charge the printer, turn it on, then open [niim.blue](https://niim.blue/) in a supported browser.
4. Connect to the printer over Bluetooth. Open the printer's gear menu and choose the downloaded `.bin` file under firmware/update.
5. Check the version shown by the flasher, press **Burn**, and confirm. Keep the page open and in the foreground until it reports completion. Do not turn off the printer during flashing.
6. Turn the printer back on if it powered off. Reconnect in the NIIMBOT app, calibrate the labels, and print one test label before a full batch.

If the printer does not appear in the browser's Bluetooth list, make sure it is awake and nearby, Bluetooth is enabled, and the page is opened directly in Chrome/Edge rather than inside another app. On Linux, USB serial flashing may also require granting your user access to the serial port; Bluetooth is the simpler route.

See the [NiimBlue flashing guide](https://github.com/MultiMote/niimblue/wiki/Flashing-firmwares) for its screenshots and additional notes.

## Optional: flash from a terminal

Install Node.js, open Terminal (macOS/Linux) or PowerShell (Windows), and run the command for the exact printer version. Replace the sample printer name with the B1 name shown by the app or scanner.

```sh
npx --yes @mmote/niimblue-node flash -t ble -a "B1-DEVICE-NAME" -n 5.22 -f "firmware/B1_5.22_thirdparty_coeff700.bin"
```

For HW 6.01 / FW 6.19, use `-n 6.19` and `firmware/B1_6.19_thirdparty_coeff700_align_once.bin`.

The same `npx` command is available in macOS Terminal, Windows PowerShell, and Linux terminals after installing Node.js. For Bluetooth flashing, use the printer's B1 name with `-t ble`; for USB serial, choose `-t serial` and pass the correct port instead.

After flashing, the printer turns itself off. Turn it back on, load the label roll, and run label calibration in the NIIMBOT app before printing.

## Build and source notes

See [`src/README.md`](src/README.md) for the patch inputs, expected hashes, and rebuild steps. The 5.22 profile raises 15 heat coefficients from 400 to 700. The 6.19 profile raises the no-RFID heat multiplier and gates the added gap-seek flag so it is armed once per power cycle; the latter was verified with two copies in one job.

## Safety

These are experimental modifications for devices you own. A wrong model or firmware image can make a printer unusable. Keep an unmodified same-version image for recovery, use a charged printer, and do not install an image if the model or version differs from the compatibility table. Use at your own risk.
