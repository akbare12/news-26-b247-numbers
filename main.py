# main.py — news-image-20261126 entry for account b247 (Trio A, numbers variant).
# Standard library only. Copies the pre-rendered entry.png (built by gen.py
# with Pillow at build time) into the grader's output directory.
# The image is a one-day newspaper front page, "THE WORLD IN ONE DAY",
# summing up Thursday 26 November 2026: Macy's 100th Thanksgiving parade
# postponed for weather, the IRGC tanker-mine claim in Hormuz, and the
# global market rebound after the Trump tariff salvo — plus 34 more stories
# across six regions, a world map with numbered pins, an ALSO TODAY list,
# a DATE CHECK box for stories from other days, and a HOW SURE legend.
# Run: MAKEFUN_OUTPUT_DIR=out python3 main.py  (writes out/entry.png)
# The output file is written with shutil.copyfile so it keeps normal
# readable permissions (0644); no temporary files are used.
import os
import shutil
import struct


def _source_path():
    """Absolute path of entry.png shipped beside this file in the repo."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def _dest_path():
    """Grader output path: $MAKEFUN_OUTPUT_DIR/entry.png, default ./out."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def _png_dimensions(path):
    """Read width/height from the PNG IHDR chunk (bytes 16..24)."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    assert len(header) >= 33, "entry.png is too short to be a PNG"
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG file"
    assert header[12:16] == b"IHDR", "entry.png has no IHDR chunk"
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def _check_png(path):
    """The entry must be a whole PNG within the bounty caps.

    Caps (RULES.txt): at most 1 MiB and at most 1024 by 1024 pixels.
    The file shipped here is 1024x1024; the check guards against a
    future rebuild accidentally breaking either cap.
    """
    width, height = _png_dimensions(path)
    assert width <= 1024 and height <= 1024, "entry.png exceeds 1024x1024"
    assert width > 0 and height > 0, "entry.png has a zero dimension"
    size = os.path.getsize(path)
    assert 0 < size <= 1048576, "entry.png exceeds the 1 MiB cap"
    return size, width, height


def main():
    src = _source_path()
    dst = _dest_path()
    size, width, height = _check_png(src)
    out_dir = os.path.dirname(dst)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # Plain copy: the destination keeps ordinary readable permissions
    # (0644 under a normal umask) so the grader can read it back.
    # Set the mode explicitly: this VM's shell umask (0007) would otherwise
    # leave the copy at 0660, unreadable by the grader's other user.
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    assert os.path.getsize(dst) == size, "copied entry.png size mismatch"
    copied_w, copied_h = _png_dimensions(dst)
    assert (copied_w, copied_h) == (width, height), "copied PNG changed size"
    print("wrote %s (%d bytes, %dx%d)" % (dst, size, width, height))


if __name__ == "__main__":
    main()
