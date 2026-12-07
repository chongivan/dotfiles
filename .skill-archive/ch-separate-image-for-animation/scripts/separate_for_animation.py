#!/usr/bin/env python3
"""Split a character image into full-canvas animation layers using simple masks."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

from PIL import Image, ImageChops, ImageDraw


def numbers(text: str) -> list[float]:
    return [float(part) for part in text.split(",") if part.strip()]


def parse_shape(spec: str) -> tuple[str, list[float], dict[str, float]]:
    kind, rest = spec.split(":", 1)
    params_text, *option_parts = rest.split(";")
    opts: dict[str, float] = {}
    for option in option_parts:
        if not option:
            continue
        key, value = option.split("=", 1)
        opts[key.strip()] = float(value)
    return kind.strip(), numbers(params_text), opts


def draw_shape(draw: ImageDraw.ImageDraw, spec: str, fill: int) -> None:
    kind, vals, opts = parse_shape(spec)
    if kind == "rect":
        draw.rectangle(tuple(vals[:4]), fill=fill)
    elif kind == "rounded_rect":
        radius = vals[4] if len(vals) > 4 else opts.get("radius", 0)
        draw.rounded_rectangle(tuple(vals[:4]), radius=radius, fill=fill)
    elif kind == "ellipse":
        draw.ellipse(tuple(vals[:4]), fill=fill)
    elif kind == "polygon":
        if len(vals) < 6 or len(vals) % 2:
            raise ValueError(f"polygon needs x,y pairs: {spec}")
        draw.polygon(list(zip(vals[0::2], vals[1::2])), fill=fill)
    elif kind == "line":
        if len(vals) < 4 or len(vals) % 2:
            raise ValueError(f"line needs x,y pairs: {spec}")
        width = int(opts.get("width", 16))
        draw.line(list(zip(vals[0::2], vals[1::2])), fill=fill, width=width, joint="curve")
    else:
        raise ValueError(f"unknown shape kind {kind!r}")


def make_mask(size: tuple[int, int], shapes: Iterable[str], erases: Iterable[str]) -> Image.Image:
    mask = Image.new("L", size, 0)
    draw = ImageDraw.Draw(mask)
    for shape in shapes:
        draw_shape(draw, shape, 255)
    for shape in erases:
        draw_shape(draw, shape, 0)
    return mask


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--part-name", required=True)
    parser.add_argument("--shape", action="append", default=[], help="Mask add shape, e.g. ellipse:x1,y1,x2,y2")
    parser.add_argument("--erase", action="append", default=[], help="Mask erase shape")
    args = parser.parse_args()

    source = Image.open(args.source).convert("RGB")
    white = Image.new("RGB", source.size, "white")
    mask = make_mask(source.size, args.shape, args.erase)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    part = white.copy()
    part.paste(source, (0, 0), mask)
    rest = source.copy()
    rest.paste(white, (0, 0), mask)
    recombined = rest.copy()
    recombined.paste(part, (0, 0), mask)
    diff = ImageChops.difference(source, recombined)

    prefix = args.part_name
    mask.save(args.out_dir / f"{prefix}-mask.png")
    part.save(args.out_dir / f"{prefix}.png")
    rest.save(args.out_dir / f"without-{prefix}.png")
    recombined.save(args.out_dir / f"recombined-{prefix}.png")
    diff.save(args.out_dir / f"diff-{prefix}.png")

    labels = [
        ("original", source),
        (prefix, part),
        (f"without {prefix}", rest),
        ("recombined", recombined),
        ("diff x12", diff.point(lambda v: min(255, v * 12))),
    ]
    cell_w, cell_h = 340, 410
    board = Image.new("RGB", (cell_w * len(labels), cell_h), "white")
    board_draw = ImageDraw.Draw(board)
    for i, (label, image) in enumerate(labels):
        thumb = image.copy()
        thumb.thumbnail((cell_w - 20, cell_h - 54), Image.Resampling.LANCZOS)
        x = i * cell_w + (cell_w - thumb.width) // 2
        y = 38 + (cell_h - 54 - thumb.height) // 2
        board.paste(thumb, (x, y))
        board_draw.text((i * cell_w + 10, 12), label, fill=(0, 0, 0))
    board.save(args.out_dir / f"proof-{prefix}.jpg", quality=95)

    print(f"source: {args.source} {source.size[0]}x{source.size[1]}")
    print(f"part: {args.out_dir / f'{prefix}.png'}")
    print(f"rest: {args.out_dir / f'without-{prefix}.png'}")
    print(f"proof: {args.out_dir / f'proof-{prefix}.jpg'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
