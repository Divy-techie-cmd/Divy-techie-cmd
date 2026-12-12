#!/usr/bin/env python3
"""Generate a looping neon-green dot-matrix GIF portrait from a real photo.

Usage:
    python -m pip install Pillow
    python generate_portrait.py profile-source.png
    python generate_portrait.py my-photo.jpg --output portrait.gif

The source image is read locally and is never uploaded anywhere.
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps


def make_frames(source: Path, output: Path, size: int = 420, grid: int = 112,
                frames: int = 16, duration: int = 90) -> None:
    if not source.is_file():
        raise FileNotFoundError(f"Input portrait not found: {source}")
    if not 240 <= size <= 900:
        raise ValueError("--size must be between 240 and 900")
    if not 48 <= grid <= 180:
        raise ValueError("--grid must be between 48 and 180")
    if not 8 <= frames <= 48:
        raise ValueError("--frames must be between 8 and 48")

    # Fit the complete portrait into a square canvas; avoid cutting off head/shoulders.
    with Image.open(source) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((size - 24, size - 24), Image.Resampling.LANCZOS)
        base = Image.new("RGB", (size, size), (0, 0, 0))
        base.paste(im, ((size - im.width) // 2, (size - im.height) // 2))

    # Increase tonal separation so facial features remain legible as dots.
    gray = ImageOps.grayscale(base)
    gray = ImageEnhance.Contrast(gray).enhance(1.38)
    gray = ImageEnhance.Brightness(gray).enhance(1.10)
    sample = gray.resize((grid, grid), Image.Resampling.LANCZOS)
    values = sample.load()

    cell = size / grid
    radius_base = max(0.7, cell * 0.20)
    green = (45, 255, 105)
    frames_out: list[Image.Image] = []

    for frame_no in range(frames):
        phase = 2 * math.pi * frame_no / frames
        canvas = Image.new("RGBA", (size, size), (0, 0, 0, 255))
        glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        glow_draw = ImageDraw.Draw(glow)
        draw = ImageDraw.Draw(canvas)

        for gy in range(grid):
            for gx in range(grid):
                intensity = values[gx, gy] / 255.0
                # Suppress near-black pixels while keeping hair, glasses and jacket detail.
                level = max(0.0, (intensity - 0.045) / 0.955)
                if level < 0.035:
                    continue
                wave = 0.84 + 0.16 * math.sin(phase + gx * 0.13 + gy * 0.09)
                scan_distance = abs((gy / grid) - ((frame_no / frames) % 1.0))
                scan_boost = 1.0 + 0.23 * max(0.0, 1.0 - scan_distance * 22.0)
                alpha = min(255, int((24 + level ** 0.82 * 215) * wave * scan_boost))
                radius = radius_base * (0.72 + level * 0.62)
                cx = (gx + 0.5) * cell
                cy = (gy + 0.5) * cell
                box = (cx - radius, cy - radius, cx + radius, cy + radius)
                draw.ellipse(box, fill=(*green, alpha))
                glow_radius = radius * 2.15
                glow_draw.ellipse((cx-glow_radius, cy-glow_radius,
                                   cx+glow_radius, cy+glow_radius),
                                  fill=(green[0], green[1], green[2], int(alpha * 0.10)))

        # Very restrained halo and a thin moving scanline.
        glow = glow.filter(ImageFilter.GaussianBlur(radius=max(1, size // 180)))
        canvas = Image.alpha_composite(canvas, glow).convert("RGB")
        scan_y = int(((frame_no / frames) * (size + 20) - 10) % (size + 20))
        scan = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        sd = ImageDraw.Draw(scan)
        if 0 <= scan_y < size:
            sd.rectangle((0, scan_y, size, min(size - 1, scan_y + 1)),
                         fill=(65, 255, 130, 48))
            if scan_y + 2 < size:
                sd.rectangle((0, scan_y + 2, size, scan_y + 2),
                             fill=(65, 255, 130, 13))
        canvas = Image.alpha_composite(canvas.convert("RGBA"), scan).convert("RGB")
        # A subtle frame-wide pulse prevents a completely static-looking display.
        pulse = 0.97 + 0.03 * math.sin(phase)
        if pulse < 1:
            canvas = ImageEnhance.Brightness(canvas).enhance(pulse)
        frames_out.append(canvas.convert("P", palette=Image.Palette.ADAPTIVE, colors=128))

    output.parent.mkdir(parents=True, exist_ok=True)
    frames_out[0].save(output, save_all=True, append_images=frames_out[1:],
                       duration=duration, loop=0, optimize=True, disposal=2)
    with Image.open(output) as check:
        count = getattr(check, "n_frames", 1)
        if count < 2 or check.info.get("loop") != 0:
            raise RuntimeError("GIF validation failed: expected multiple frames and infinite loop")
    print(f"Created {output} ({output.stat().st_size:,} bytes; {count} frames; infinite loop)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default="profile-source.webp",
                        help="Your local portrait photo (PNG/JPG/WEBP)")
    parser.add_argument("--output", default="portrait.gif")
    parser.add_argument("--size", type=int, default=420)
    parser.add_argument("--grid", type=int, default=112,
                        help="Dot matrix resolution; higher values retain more detail")
    parser.add_argument("--frames", type=int, default=16)
    parser.add_argument("--duration", type=int, default=90, help="Milliseconds per frame")
    args = parser.parse_args()
    make_frames(Path(args.input), Path(args.output), args.size, args.grid,
                args.frames, args.duration)


if __name__ == "__main__":
    main()
