#!/usr/bin/env python3
"""Export a .drawio file to PNG (and optionally SVG) with draw.io desktop.

Usage:
    python export_drawio.py --check                 # only report whether draw.io desktop was found
    python export_drawio.py diagram.drawio          # writes diagram.png at double resolution
    python export_drawio.py diagram.drawio --svg    # also writes diagram.svg (self-contained, light theme)
    python export_drawio.py diagram.drawio --review # also writes diagram_review/: an overview and full-size tiles
    python export_drawio.py diagram.drawio -o out.png --scale 3

Uses only the standard library. Exit code 0 on success, 1 if draw.io desktop
is missing, the export failed, or the PNG came out cut.
"""
import argparse
import math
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


def read_png(path):
    """Decode an 8-bit PNG. Returns (width, height, bytes per pixel, list of rows)."""
    b = open(path, "rb").read()
    pos, idat, w, h, ctype = 8, b"", 0, 0, 2
    while pos < len(b):
        n, typ = struct.unpack(">I4s", b[pos:pos + 8])
        data = b[pos + 8:pos + 8 + n]
        if typ == b"IHDR":
            w, h, _depth, ctype = struct.unpack(">IIBB", data[:10])
        elif typ == b"IDAT":
            idat += data
        pos += 12 + n
    bpp = {2: 3, 6: 4, 0: 1, 4: 2}[ctype]
    raw = zlib.decompress(idat)
    stride = w * bpp
    prev = bytearray(stride)
    rows = []
    for y in range(h):
        f = raw[y * (stride + 1)]
        line = bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        if f == 1:
            for i in range(bpp, stride):
                line[i] = (line[i] + line[i - bpp]) & 255
        elif f == 2:
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 255
        elif f == 3:
            for i in range(stride):
                line[i] = (line[i] + ((line[i - bpp] if i >= bpp else 0) + prev[i]) // 2) & 255
        elif f == 4:
            for i in range(stride):
                a = line[i - bpp] if i >= bpp else 0
                up = prev[i]
                c = prev[i - bpp] if i >= bpp else 0
                p = a + up - c
                pa, pb, pc = abs(p - a), abs(p - up), abs(p - c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else up if pb <= pc else c)) & 255
        rows.append(line)
        prev = line
    return w, h, bpp, rows


def write_png(path, w, h, bpp, rows):
    ctype = {3: 2, 4: 6, 1: 0, 2: 4}[bpp]

    def chunk(typ, data):
        return struct.pack(">I", len(data)) + typ + data + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + bytes(r) for r in rows)
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, ctype, 0, 0, 0))
                           + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))


def png_is_cut(png):
    """True when drawing reaches the right or bottom edge of the PNG.

    A complete export ends in a blank margin. draw.io desktop cuts images that
    are larger than the screen it runs on, without reporting an error: the file
    has the right size but its content is enlarged and partly missing.
    """
    w, h, bpp, rows = png

    def inked(px):
        if bpp in (2, 4) and px[-1] == 0:  # transparent counts as blank
            return False
        return min(px[:3 if bpp >= 3 else 1]) < 240

    x = (w - 3) * bpp
    if any(inked(r[x:x + bpp]) for r in rows):
        return True
    last = rows[h - 3]
    return any(inked(last[i * bpp:i * bpp + bpp]) for i in range(0, w, 7))


def run_drawio(exe, args, dst):
    # A low device scale factor lets draw.io render images larger than the screen.
    cmd = [exe, "--force-device-scale-factor=0.25"] + args
    if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
        cmd.insert(1, "--no-sandbox")
        if shutil.which("xvfb-run"):
            cmd = ["xvfb-run", "-a"] + cmd
    # draw.io prints harmless cache warnings on stderr; the file on disk is the real signal.
    before = dst.stat().st_mtime_ns if dst.exists() else None
    proc = subprocess.run(cmd, capture_output=True, text=True)
    ok = dst.exists() and dst.stat().st_size > 0 and (before is None or dst.stat().st_mtime_ns > before)
    return ok, proc.stdout + proc.stderr


def export_png(exe, src, dst, scale, border):
    return run_drawio(exe, ["-x", "-f", "png", "-s", str(scale), "-b", str(border), "-o", str(dst), str(src)], dst)


def export_svg(exe, src, dst, border):
    """Self-contained SVG: icons embedded and a fixed light theme.

    Without these options the SVG points to draw.io's own icon files, which
    show as broken images anywhere else, and it turns dark in a dark viewer.
    """
    base = ["-x", "-f", "svg", "--embed-svg-images", "-b", str(border), "-o", str(dst), str(src)]
    out = ""
    for theme in (["--theme", "light"], ["--svg-theme", "light"]):  # newer and older draw.io versions
        ok, out = run_drawio(exe, base[:4] + theme + base[4:], dst)
        if ok:
            return True, out
    return False, out


def write_review(exe, src, png_path, png, scale, border):
    """Write an overview that fits a screen and full-size tiles, for checking small text."""
    w, h, bpp, rows = png
    folder = png_path.with_name(png_path.stem + "_review")
    folder.mkdir(exist_ok=True)
    for old in folder.glob("*.png"):
        old.unlink()
    overview = folder / "overview.png"
    ov_scale = round(min(1.0, 1600 / (w / scale)), 3)
    ok, out = export_png(exe, src, overview, ov_scale, border)
    if not ok:
        sys.stderr.write(out)
    cols, rws = math.ceil(w / 1600), math.ceil(h / 1100)
    tw, th = math.ceil(w / cols), math.ceil(h / rws)
    for r in range(rws):
        for c in range(cols):
            x0, y0 = c * tw, r * th
            x1, y1 = min(w, x0 + tw), min(h, y0 + th)
            write_png(folder / f"tile_r{r + 1}_c{c + 1}.png", x1 - x0, y1 - y0, bpp,
                      [row[x0 * bpp:x1 * bpp] for row in rows[y0:y1]])
    return folder, cols * rws


def main():
    p = argparse.ArgumentParser(description="Export a .drawio file with draw.io desktop.")
    p.add_argument("input", nargs="?", help="path of the .drawio file")
    p.add_argument("-o", "--output", help="PNG output path (default: next to the input)")
    p.add_argument("--svg", action="store_true", help="also export a self-contained SVG next to the PNG")
    p.add_argument("--review", action="store_true", help="also write <name>_review/ with an overview and full-size tiles")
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

    png_path = Path(args.output).resolve() if args.output else src.with_suffix(".png")
    ok, out = export_png(exe, src, png_path, args.scale, args.border)
    if not ok:
        sys.stderr.write(out + "PNG export failed.\n")
        return 1
    png = read_png(png_path)
    if args.border >= 3 and png_is_cut(png):
        sys.stderr.write("The PNG is cut at the right or bottom edge: draw.io could not render the whole diagram "
                         "at this scale. Do not deliver it. Export again with a lower --scale.\n")
        return 1
    print(f"PNG: {png_path} ({png[0]} x {png[1]}, complete)")
    if args.svg:
        svg = png_path.with_suffix(".svg")
        ok, out = export_svg(exe, src, svg, args.border)
        if not ok:
            sys.stderr.write(out + "SVG export failed.\n")
            return 1
        print(f"SVG: {svg}")
    if args.review:
        folder, n = write_review(exe, src, png_path, png, args.scale, args.border)
        print(f"Review: {folder} (overview.png and {n} tiles at full size)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
