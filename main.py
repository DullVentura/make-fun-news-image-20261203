#!/usr/bin/env python3
"""news-image-20261203 entry: publish the 3 December 2026 front page.

The front page itself lives in art.png next to this file: a 1024x1024
front page drawn for Thursday 3 December 2026 - v3 widens v2 to thirteen
illustrated stories (Kyiv under fire, a planet past 2C, Kim's visit
ends, Kim Keon Hee's five-year term, Nepal's toll 5,366, 224 feared
dead off Mauritania, Nvidia on the Hill, Nobel chair ousted, missiles
over Riyadh, Eisenkot fights on, a weapon in orbit, the Epstein bill
to Trump, 500 troops on standby for Gaza) plus an index of 24 more
stories from twelve regions - 37 stories in one image. Running this
program places a copy at $MAKEFUN_OUTPUT_DIR/entry.png (or
/output/entry.png) after checking the bytes are a whole PNG inside the
competition's limits, then reads the copy back and confirms the digest
matches, so repeated runs agree byte for byte.

Only the standard library is used. No network, no clock, no random
numbers: same input, same output, every run.
"""

import hashlib
import os
import struct
import sys
import zlib

PNG_SIGNATURE = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
PNG_IEND = bytes([0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4E, 0x44,
                  0xAE, 0x42, 0x60, 0x82])
MAX_BYTES = 1024 * 1024
MAX_EDGE = 1024


def die(reason):
    sys.stderr.write("error: " + reason + "\n")
    return 1


def png_size(data):
    # Width and height live in the IHDR chunk, big-endian uint32s.
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def run():
    base = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(base, "art.png"), "rb") as f:
            data = f.read()
    except OSError as err:
        return die("art.png unreadable: %s" % err)
    if len(data) < 33 or data[:8] != PNG_SIGNATURE:
        return die("art.png is not a PNG")
    if data[12:16] != b"IHDR" or struct.unpack(">I", data[8:12])[0] != 13:
        return die("art.png has no valid IHDR chunk")
    if data[24] != 8 or data[25] != 2:
        return die("art.png is not 8-bit truecolor RGB (bit depth %d, "
                   "color type %d)" % (data[24], data[25]))
    ihdr_crc = struct.unpack(">I", data[29:33])[0]
    if ihdr_crc != (zlib.crc32(b"IHDR" + data[16:29]) & 0xffffffff):
        return die("art.png has a corrupt IHDR chunk (bad CRC)")
    if len(data) > MAX_BYTES:
        return die("art.png is %d bytes, over the 1 MiB limit"
                   % len(data))
    width, height = png_size(data)
    if width != MAX_EDGE or height != MAX_EDGE:
        return die("art.png is %dx%d, not the 1024x1024 front page"
                   % (width, height))
    if data[-12:] != PNG_IEND:
        return die("art.png does not end with the PNG IEND chunk")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.png")
        with open(out_path, "wb") as f:
            f.write(data)
        with open(out_path, "rb") as f:
            back = f.read()
    except OSError as err:
        return die("cannot write output: %s" % err)
    if hashlib.sha256(back).hexdigest() != hashlib.sha256(data).hexdigest():
        return die("output bytes differ from art.png")
    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (out_path, len(data), width, height,
             hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(run())
