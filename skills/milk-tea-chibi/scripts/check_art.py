#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["Pillow>=10.3"]
# ///
"""Read-only checks for exported chibi stickers, avatars and sheets."""
import argparse
import hashlib
from pathlib import Path

from PIL import Image


def check(path, options, seen):
    issues = []
    with Image.open(path) as art:
        art.load()
        width, height = art.size
        size = path.stat().st_size
        print(f"{path.name}  {art.format}  {width}×{height}  {size:,} bytes")
        if options.square and width != height:
            issues.append("画幅不是 1:1")
        if options.max_bytes is not None and size >= options.max_bytes:
            issues.append(f"文件需小于 {options.max_bytes:,} 字节")
        if options.landmarks is not None:
            # These y-coordinates are supplied by a human or a visual review.
            # They are not automatically inferred from hair, a scarf or a hat.
            top, chin, hem, sole = options.landmarks
            if not 0 <= top < chin < hem < sole <= height:
                issues.append("纵坐标应从上到下依次为发顶、下巴、衣摆、鞋底，且在图内")
            else:
                spans = (chin - top, hem - chin, sole - hem)
                ratios = [100 * n / (sole - top) for n in spans]
                print("  按输入坐标计算  " + " / ".join(f"{x:.1f}%" for x in ratios))
                if any(abs(x - target) > 3 for x, target in zip(ratios, (35, 33, 32))):
                    issues.append("某段偏离常规站姿超过 3 个百分点，请对照定稿复查")
        if not options.cutout:
            return issues
        if art.format != "PNG" or not ("A" in art.getbands() or "transparency" in art.info):
            return issues + ["透明贴纸需要带透明信息的 PNG"]

        if options.poses is not None:
            # Compare decoded pixels, independent of filenames, PNG metadata or compression.
            pixels = art.convert("RGBA").tobytes()
            key = (art.size, hashlib.sha256(pixels).digest())
            if key in seen:
                issues.append(f"与 {seen[key]} 的图像像素完全相同，请检查动作是否重复")
            else:
                seen[key] = path.name

        # Read the alpha of palette PNGs as well as RGBA. Never change the source.
        alpha = art.getchannel("A") if "A" in art.getbands() else art.convert("RGBA").getchannel("A")
        counts = alpha.histogram()
        area = width * height
        clear = sum(counts[:8]) / area
        solid = sum(counts[192:]) / area
        print(f"  近透明 {clear:.1%}  主体实色 {solid:.1%}")
        if sum(counts[8:160]) / area > 0.02:
            print("  提醒  半透明像素偏多，请在深色背景上目检描边是否有雾状光晕")
        if clear < 0.01 or solid < 0.01:
            issues.append("透明区或主体不足 1%，检查假透明背景或空白图")
        if any(alpha.getpixel((x, y)) > 16 for x in (0, width-1) for y in (0, height-1)):
            issues.append("贴纸四角未完全留白")
        # A nonzero bounding box can include barely visible generation noise.
        data = alpha.tobytes()
        edges = [data[:width], data[-width:], data[::width], data[width-1::width]]
        touched = [side for side, edge in zip("上下左右", edges)
                   if sum(a >= 128 for a in edge) >= max(2, len(edge) // 400)]
        if touched:
            issues.append("可见轮廓触及" + "、".join(touched) + "边，请检查发顶、鞋底和描边")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", type=Path, nargs="+")
    parser.add_argument("--square", action="store_true", help="Require a square canvas.")
    parser.add_argument("--cutout", action="store_true", help="Check PNG transparency and outer edges.")
    parser.add_argument("--max-bytes", type=int, help="Strict upper bound on file size in bytes.")
    parser.add_argument("--poses", type=int, metavar="N",
                        help="Expect N distinct square transparent pose PNGs. Exclude the card.")
    parser.add_argument("--landmarks", type=int, nargs=4, metavar=("TOP", "CHIN", "HEM", "SOLE"),
                        help="Compare four manually observed pixel y-coordinates on one front view.")
    args = parser.parse_args()
    if args.landmarks is not None and (len(args.images) != 1 or args.poses is not None):
        parser.error("--landmarks 只用于一张独立正面图，不与 --poses 同用。")
    if args.poses is not None:
        if args.poses < 1 or len(args.images) != args.poses:
            parser.error(f"需要 {args.poses} 张动作图，实际收到 {len(args.images)} 张。请勿计入基础卡。")
        args.square = args.cutout = True
    failed = False
    seen = {}
    for path in args.images:
        try:
            issues = check(path, args, seen)
        except (OSError, ValueError, Image.DecompressionBombError) as exc:
            issues = [f"无法读取 {path.name} ({exc})"]
        if issues:
            failed = True
            print("  CHECK  " + " / ".join(issues))
        else:
            print("  OK")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
