# Xiaomi Pad 8 / Pad 9 (`yupei` / `yupei_d`)

PixelOS 17.0 (`seventeen`) device tree for Xiaomi Pad 8 (`yupei`) and Xiaomi Pad 9 (`yupei_d`, SM8735P / `tuna`).

## Repositories

Machine-readable dependencies live in [`custom.dependencies`](custom.dependencies). All `DaVinci42` device and kernel repositories are clean forks rebased on `PixelOS-Devices` with original authors preserved.

| Path | Repository (`seventeen`) | Upstream Base |
| --- | --- | --- |
| `device/xiaomi/yupei` | [DaVinci42/android_device_xiaomi_yupei](https://github.com/DaVinci42/android_device_xiaomi_yupei) | [PixelOS-Devices/android_device_xiaomi_yupei](https://github.com/PixelOS-Devices/android_device_xiaomi_yupei) |
| `kernel/xiaomi/sm8735` | [DaVinci42/android_kernel_xiaomi_sm8735](https://github.com/DaVinci42/android_kernel_xiaomi_sm8735) | [PixelOS-Devices/android_kernel_xiaomi_sm8735](https://github.com/PixelOS-Devices/android_kernel_xiaomi_sm8735) |
| `kernel/xiaomi/sm8735-modules` | [DaVinci42/android_kernel_xiaomi_sm8735-modules](https://github.com/DaVinci42/android_kernel_xiaomi_sm8735-modules) | [PixelOS-Devices/android_kernel_xiaomi_sm8735-modules](https://github.com/PixelOS-Devices/android_kernel_xiaomi_sm8735-modules) |
| `kernel/xiaomi/sm8735-devicetrees` | [DaVinci42/android_kernel_xiaomi_sm8735-devicetrees](https://github.com/DaVinci42/android_kernel_xiaomi_sm8735-devicetrees) | [PixelOS-Devices/android_kernel_xiaomi_sm8735-devicetrees](https://github.com/PixelOS-Devices/android_kernel_xiaomi_sm8735-devicetrees) |
| `hardware/xiaomi` | [PixelOS-AOSP/android_hardware_xiaomi](https://github.com/PixelOS-AOSP/android_hardware_xiaomi) | — |
| `vendor/xiaomi/yupei` | Extracted via `./extract-files.py` | Stock HyperOS OTA |
| `vendor/xiaomi/yupei-camera` *(optional)* | [DaVinci42/proprietary_vendor_xiaomi_yupei-camera](https://github.com/DaVinci42/proprietary_vendor_xiaomi_yupei-camera) | — |

## Specs

- **SoC**: Qualcomm SM8735P (`tuna` / `tunap`), Wi-Fi-only (WCN7750 Wi-Fi 7 / BT 5.4)
- **Display & Input**: 11.2" 3200x2136 144Hz LCD (NT36532 DSC, KTZ8866), `nt36532` touch + Focus Pen, Nanosic 803x keyboard, `xiaomi_hall`
- **Audio / Camera / Power**: Quad speakers (`fs19xx` / `sia91xx`), 13MP `ov13b10` + 8MP `ov08d10`, Xiaomi MCA (`bq25960`, `qbg`, `onewire`, `sc96231` pen TX, bypass charging)

## Notes

- **KMI**: Keeps `CONFIG_SCHEDSTATS=y` (`task_struct.pid == 0x618`) for official GKI `android15-6.6` KernelSU LKM compatibility with zero kernel root patches.
- **AVB**: Requires `Flags: 0` `SHA256_RSA4096` `vbmeta`/`vbmeta_system` with stock `pvmfw`/`countrycode` descriptors and `BOARD_USES_GENERIC_KERNEL_IMAGE := true`.
- **Camera**: Optional `vendor/xiaomi/yupei-camera` is loaded via `inherit-product-if-exists`; omitting it falls back to `Aperture`.
