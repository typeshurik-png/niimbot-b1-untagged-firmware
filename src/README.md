# Patch sources and reproducible builds

The checked-in `firmware/` directory contains the two modified images used in the test. The vendor's original firmware and upstream community base binaries are not included. Obtain exact matching inputs from the sources below and verify their hashes before building.

## B1 HW 5.10 / FW 5.22

The final image changes only the 15 no-RFID heat coefficients from 400.0 to 700.0 in the established full-quality 5.22 image.

1. Get `B1_5.22_thirdparty_fullquality.bin` from the [ThreeDaPrint/niimbot 5.22 repository](https://github.com/ThreeDaPrint/niimbot).
2. Place it next to `5.22/build_B1_5.22_coeff700.py`.
3. Verify its MD5 is `9826e1c1869060ae11daaadb27c3a637`.
4. Run:

   ```sh
   python3 5.22/build_B1_5.22_coeff700.py
   ```

The output must have MD5 `483d3a2657ff1726f907614c42c6998e`.

The build script's upstream base was made from stock `B1_5.22.bin` (MD5 `eae22cd5cb04d4d4bc4d67f49191af88`) and the community patch base `B1_5.22_density_coeff.bin` (MD5 `023ff56326fe8c65f01b68f32ebdba99`). The original 5.22 sources are listed in the [upstream repository](https://github.com/ThreeDaPrint/niimbot); they are not redistributed here.

## B1 HW 6.01 / FW 6.19

The final image is built in three steps. It keeps the 6.19 no-RFID heat override at 700.0 and adds a one-shot latch to the gap-align helper. The latch fix was tested on a physical B1 with two copies in one print job.

### Inputs

- Official B1 6.19 image `B1_6.19_stock.bin` from the [B1 firmware collection](https://fw.niim.blue/stable/B1/), expected MD5 `fd9efd1441b5f05ca46c310b8d162dc1`.
- Community `B1_6.19_density_coeff.bin` from [lotabout/niimbot, branch `niimbot-hw6.01`](https://github.com/lotabout/niimbot/tree/niimbot-hw6.01), expected MD5 `1553badbc6b1b53cb36919786149e2de`.

Place both inputs next to `6.19/build_patched.py`.

### Build steps

```sh
cd src/6.19
python3 build_patched.py
python3 build_B1_6.19_coeff700_align7.py
python3 build_B1_6.19_coeff700_align_once.py
```

Expected MD5 values:

- `B1_6.19_density_align7.bin` (base, 400.0 multiplier): `540ef521d7416cfe1eb561b6effcb0b4`.
- `B1_6.19_thirdparty_coeff700_align7.bin` (700.0 multiplier): `576359562b8db1321f6be7333e933d17`.
- `B1_6.19_thirdparty_coeff700_align_once.bin` (final): `4dfc397c3a78bff3a1ce3b65f5f319c1`.

Each follow-up script verifies the input hash before modifying it. The coefficient builder reads `B1_6.19_density_align7.bin`, and the final helper builder reads the `coeff700_align7` output.

## Attribution

- `@mmote/niimbluelib` / `@mmote/niimblue-node` — printer protocol and flashing utility: https://github.com/MultiMote/niimbluelib
- NIIMBOT firmware collection — stock-image reference and hashes: https://fw.niim.blue/
- 5.22 full-quality patch base: https://github.com/ThreeDaPrint/niimbot
- 6.19 community patch base: https://github.com/lotabout/niimbot/tree/niimbot-hw6.01

The source scripts and modified firmware images in this project are experimental. The vendor firmware embedded in the modified images remains subject to its own terms; original stock images are not included.
