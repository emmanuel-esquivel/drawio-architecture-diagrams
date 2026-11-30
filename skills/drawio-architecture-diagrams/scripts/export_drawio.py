#!/usr/bin/env python3
"""Export a .drawio file to PNG (and optionally SVG) with draw.io desktop.

Usage:
    python export_drawio.py --check                 # only report whether draw.io desktop was found
    python export_drawio.py diagram.drawio          # writes diagram.png at double resolution
    python export_drawio.py diagram.drawio --svg    # also writes diagram.svg
    python export_drawio.py diagram.drawio -o out.png --scale 3

Uses only the standard library. Exit code 0 on success, 1 if draw.io desktop
is missing or the export failed.
"""
import argparse
import os
import shutil
import struct
import subprocess
import sys
import zlib
import xml.etree.ElementTree as ET
from pathlib import Path


def find_drawio():
    """Return the path of the draw.io desktop executable, or None."""
    env = os.environ.get("DRAWIO_PATH")
    if env and Path(env).is_file():
        return env
    for name in ("drawio", "draw.io"):
        found = shutil.which(name)
        if found:
            return found
    candidates = []
    if sys.platform.startswith("win"):
        for var in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
            base = os.environ.get(var)
            if base:
                candidates.append(Path(base) / "draw.io" / "draw.io.exe")
                candidates.append(Path(base) / "Programs" / "draw.io" / "draw.io.exe")
    elif sys.platform == "darwin":
        candidates.append(Path("/Applications/draw.io.app/Contents/MacOS/draw.io"))
        candidates.append(Path.home() / "Applications/draw.io.app/Contents/MacOS/draw.io")
    else:
        candidates += [Path("/opt/drawio/drawio"), Path("/usr/bin/drawio"), Path("/snap/bin/drawio")]
    for c in candidates:
        if c.is_file():
            return str(c)
    return None


def png_is_cut(path):
    """True when drawing reaches the right or bottom edge of the PNG.

    A complete export ends in a blank margin. draw.io desktop cuts images that
    are larger than the screen it runs on, without reporting an error.
    """
    w, h, right_dirty, bottom_dirty = _edges(path)
    return right_dirty > 0 or bottom_dirty > 0


def _edges(path):
    b = open(path, "rb").read()
    pos, idat, w = 8, b"", 0
    while pos < len(b):
        n, typ = struct.unpack(">I4s", b[pos:pos + 8])
        data = b[pos + 8:pos + 8 + n]
        if typ == b"IHDR":
            w, h, depth, ctype = struct.unpack(">IIBB", data[:10])
        elif typ == b"IDAT":
            idat += data
        pos += 12 + n
    bpp = {2: 3, 6: 4, 0: 1, 4: 2}[ctype]
    raw = zlib.decompress(idat)
    stride = w * bpp
    prev = bytearray(stride)
    right_dirty = bottom_dirty = 0

    def inked(px):
        # Transparent pixels count as blank.
        if bpp in (2, 4) and px[-1] == 0:
            return False
        return min(px[:3 if bpp >= 3 else 1]) < 240

    for y in range(h):
        f = raw[y * (stride + 1)]
        line = bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        if f == 1:
            for i in range(bpp, stride): line[i] = (line[i] + line[i - bpp]) & 255
        elif f == 2:
            for i in range(stride): line[i] = (line[i] + prev[i]) & 255
        elif f == 3:
            for i in range(stride): line[i] = (line[i] + ((line[i - bpp] if i >= bpp else 0) + prev[i]) // 2) & 255
        elif f == 4:
            for i in range(stride):
                a = line[i - bpp] if i >= bpp else 0; bb = prev[i]; c = prev[i - bpp] if i >= bpp else 0
                p = a + bb - c; pa, pb, pc = abs(p - a), abs(p - bb), abs(p - c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else bb if pb <= pc else c)) & 255
        px = line[(w - 3) * bpp:(w - 3) * bpp + bpp]
        if inked(px): right_dirty += 1
        if y == h - 3:
            bottom_dirty = sum(1 for x in range(0, w, 7) if inked(line[x * bpp:x * bpp + bpp]))
        prev = line
    return w, h, right_dirty, bottom_dirty


def run_export(exe, src, dst, fmt, scale, border):
    # A low device scale factor lets draw.io render images larger than the screen.
    cmd = [exe, "--force-device-scale-factor=0.25", "-x", "-f", fmt, "-b", str(border), "-o", str(dst), str(src)]
    if fmt == "png":
        cmd[5:5] = ["-s", str(scale)]
    headless = sys.platform.startswith("linux") and not os.environ.get("DISPLAY")
    if headless:
        cmd.insert(2, "--no-sandbox")
        if shutil.which("xvfb-run"):
            cmd = ["xvfb-run", "-a"] + cmd
    # draw.io prints harmless cache warnings on stderr; the file on disk is the real signal.
    before = dst.stat().st_mtime if dst.exists() else None
    proc = subprocess.run(cmd, capture_output=True, text=True)
    ok = dst.exists() and dst.stat().st_size > 0 and (before is None or dst.stat().st_mtime > before)
    if not ok:
        sys.stderr.write(proc.stdout + proc.stderr)
    return ok


def main():
    p = argparse.ArgumentParser(description="Export a .drawio file with draw.io desktop.")
    p.add_argument("input", nargs="?", help="path of the .drawio file")
    p.add_argument("-o", "--output", help="PNG output path (default: next to the input)")
    p.add_argument("--svg", action="store_true", help="also export an SVG next to the PNG")
    p.add_argument("--scale", type=float, default=2, help="PNG scale (default 2)")
    p.add_argument("--border", type=int, default=10, help="margin in pixels (default 10)")
    p.add_argument("--check", action="store_true", help="only report whether draw.io desktop is installed")
    args = p.parse_args()

    exe = find_drawio()
    if args.check:
        print(f"draw.io desktop: {exe}" if exe else "draw.io desktop: not found")
        return 0 if exe else 1
    if not args.input:
        p.error("input file is required unless --check is used")
    if not exe:
        sys.stderr.write("draw.io desktop not found. Set DRAWIO_PATH or see references/setup.md.\n")
        return 1

    src = Path(args.input).resolve()
    if not src.is_file():
        sys.stderr.write(f"File not found: {src}\n")
        return 1
    try:
        ET.parse(src)
    except ET.ParseError as err:
        sys.stderr.write(f"The file is not well-formed XML ({err}). draw.io would export it with pieces missing; fix it first.\n")
        return 1
    png = Path(args.output).resolve() if args.output else src.with_suffix(".png")
    if not run_export(exe, src, png, "png", args.scale, args.border):
        sys.stderr.write("PNG export failed.\n")
        return 1
    if args.border >= 3 and png_is_cut(png):
        sys.stderr.write("The PNG is cut at the right or bottom edge: draw.io could not render the whole diagram at this scale. Export again with a lower --scale.\n")
        return 1
    print(f"PNG: {png}")
    if args.svg:
        svg = png.with_suffix(".svg")
        if not run_export(exe, src, svg, "svg", args.scale, args.border):
            sys.stderr.write("SVG export failed.\n")
            return 1
        print(f"SVG: {svg}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
