#!/usr/bin/env python3
"""Copy photos into the site, web-sized and without metadata (no GPS, no camera info).

    python3 scripts/add_images.py assets/img/posts/2027-03-01-my-trip  ~/Pictures/IMG_1234.HEIC  ~/Pictures/IMG_1235.jpg
    python3 scripts/add_images.py assets/img/posts/2027-03-01-my-trip  photo.jpg --name cover

Each image is rotated upright, resized so its long side is at most 1600 px,
and saved as JPEG (quality 85). Output names are lowercase versions of the
input names, or --name for a single file. iPhone HEIC files need
`pip install pillow-heif` (or ImageMagick's `magick` on the PATH).
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow is required: pip install pillow")

try:
    from pillow_heif import register_heif_opener

    register_heif_opener()
    HEIF = True
except ImportError:
    HEIF = False

MAX_SIDE = 1600


def convert(src: Path, dst: Path) -> None:
    if src.suffix.lower() in {".heic", ".heif"} and not HEIF:
        magick = shutil.which("magick") or shutil.which("convert")
        if not magick:
            sys.exit(f"{src.name}: HEIC needs `pip install pillow-heif` or ImageMagick.")
        subprocess.run(
            [magick, str(src), "-auto-orient", "-resize", f"{MAX_SIDE}x{MAX_SIDE}>", "-strip", "-quality", "85", str(dst)],
            check=True,
        )
        return
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((MAX_SIDE, MAX_SIDE))
        im.save(dst, "JPEG", quality=85, optimize=True, progressive=True)  # EXIF is not copied


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dest", help="target folder, e.g. assets/img/posts/2027-03-01-my-trip")
    ap.add_argument("images", nargs="+", help="photos to add (jpg, png, heic, ...)")
    ap.add_argument("--name", help="output name (without extension) when adding one photo, e.g. cover")
    args = ap.parse_args()

    dest = Path(args.dest)
    dest.mkdir(parents=True, exist_ok=True)
    if args.name and len(args.images) != 1:
        sys.exit("--name only works with a single photo")

    for path in map(Path, args.images):
        stem = args.name or path.stem.lower().replace(" ", "-").replace("(", "").replace(")", "")
        out = dest / f"{stem}.jpg"
        convert(path, out)
        print(f"{path}  ->  {out}  ({out.stat().st_size // 1024} KB)")
    print("\nUse them in Markdown as:  assets/img/.../<name>.jpg")


if __name__ == "__main__":
    main()
