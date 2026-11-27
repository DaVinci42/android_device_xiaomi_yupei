#!/usr/bin/env python3
#
# SPDX-FileCopyrightText: 2026 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

import struct
import sys

FDT_MAGIC = 0xD00DFEED
FDT_BEGIN_NODE = 0x00000001
FDT_END_NODE = 0x00000002
FDT_PROP = 0x00000003
FDT_NOP = 0x00000004
FDT_END = 0x00000009


def align4(offset: int) -> int:
    return (offset + 3) & ~3


def patch_fdt(buf: bytearray) -> int:
    magic, totalsize, off_dt_struct, off_dt_strings = struct.unpack_from(">4I", buf, 0)
    if magic != FDT_MAGIC:
        raise ValueError(f"Invalid FDT magic: 0x{magic:08x}")

    patched = 0
    pos = off_dt_struct
    path: list[str] = []

    while pos < totalsize:
        token = struct.unpack_from(">I", buf, pos)[0]
        pos += 4

        if token == FDT_BEGIN_NODE:
            end = buf.index(0, pos)
            name = buf[pos:end].decode("ascii", errors="replace")
            path.append(name)
            pos = align4(end + 1)
        elif token == FDT_END_NODE:
            if path:
                path.pop()
        elif token == FDT_PROP:
            prop_start = pos - 4
            val_len, nameoff = struct.unpack_from(">2I", buf, pos)
            pos += 8
            str_pos = off_dt_strings + nameoff
            str_end = buf.index(0, str_pos)
            prop_name = buf[str_pos:str_end].decode("ascii", errors="replace")
            prop_end = pos + align4(val_len)

            if path == ["", "soc", "qcom,cam-icp0"] and prop_name == "ipe_bps_pc_en":
                for off in range(prop_start, prop_end, 4):
                    struct.pack_into(">I", buf, off, FDT_NOP)
                patched += 1

            pos = prop_end
        elif token == FDT_NOP:
            continue
        elif token == FDT_END:
            break
        else:
            raise ValueError(f"Unexpected FDT token 0x{token:08x} at 0x{pos - 4:x}")

    return patched


def main() -> None:
    if len(sys.argv) < 3:
        raise SystemExit(f"Usage: {sys.argv[0]} <out-dtb-img> <in.dtb> [<in2.dtb> ...]")

    out_path = sys.argv[1]
    out_chunks = bytearray()
    total_patched = 0

    for in_path in sys.argv[2:]:
        with open(in_path, "rb") as f:
            dtb = bytearray(f.read())
        total_patched += patch_fdt(dtb)
        out_chunks.extend(dtb)

    if total_patched == 0:
        raise SystemExit("ERROR: qcom,cam-icp0/ipe_bps_pc_en not found in any input DTB")

    with open(out_path, "wb") as f:
        f.write(out_chunks)


if __name__ == "__main__":
    main()
