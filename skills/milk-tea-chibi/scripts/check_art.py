#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["Pillow>=10.3"]
# ///
"""Read-only checks for exported chibi stickers, avatars and sheets."""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image


STANDING_TARGET = (33, 28, 39)


def full_set(directory):
    """Resolve a single selected edition using the skill's output names."""
    if not directory.is_dir():
        raise ValueError(f"找不到套装目录 {directory}")
    files = [p for p in directory.iterdir() if p.is_file()]
    stickers = [directory / name for name in ("standing.png", "hero.png")]
    missing = [p.name for p in stickers if not p.is_file()]
    for prefix in ("01-", "02-", "03-"):
        matches = sorted(p for p in files if p.name.startswith(prefix)
                         and p.suffix.lower() == ".png" and len(p.stem) > len(prefix))
        if len(matches) != 1:
            missing.append(f"{prefix}*.png 应有一张，找到 {len(matches)} 张")
        else:
            stickers.append(matches[0])
    sheets = [p for p in files if p.stem == "sheet" and p.suffix.lower() in (".jpg", ".jpeg", ".png")]
    if len(sheets) != 1:
        missing.append(f"角色卡 sheet.png 或 sheet.jpg 应有一张，找到 {len(sheets)} 张")
    if missing:
        raise ValueError("套装不完整或存在多个版本：" + "、".join(missing))
    return stickers, sheets[0]


def compare_proportions(source, stickers, sheet):
    """Compare observed points with the chosen front. No landmarks are guessed."""
    def unique_keys(pairs):
        mapping = dict(pairs)
        if len(mapping) != len(pairs):
            raise ValueError("同一个文件名出现多次")
        return mapping

    if not source.is_file() or source.stat().st_size > 65536:
        raise ValueError("请提供不超过 64 KiB 的 JSON 坐标文件")
    points = json.loads(source.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
    paths = [*stickers, sheet]
    if not isinstance(points, dict) or set(points) != {p.name for p in paths}:
        expected = "、".join(p.name for p in paths)
        raise ValueError(f"坐标必须逐一对应六个实际文件名：{expected}")
    issues = []
    # The sheet uses a separate panel scale. Read only the full front drawing.
    for path in paths:
        ys = points[path.name]
        front = path == stickers[0]
        counts = (4,) if front or path == sheet else (2, 4)
        with Image.open(path) as im:
            height = im.height
        if (not isinstance(ys, list) or len(ys) not in counts
                or any(type(y) is not int or not 0 <= y <= height for y in ys)
                or any(a >= b for a, b in zip(ys, ys[1:]))):
            raise ValueError(f"{path.name} 坐标应在图内且由小到大。正面和卡面用四点，坐姿等可用前两点")
        head = (ys[1] - ys[0]) / height
        result = []
        if front:
            reference_head = head
        if path != sheet:
            relative = 100 * (head / reference_head - 1)
            result.append(f"头高占画幅 {100*head:.1f}%（相对正面 {relative:+.1f}%）")
            if abs(relative) > 6 + 1e-9:
                issues.append(f"{path.name} 画幅中头的大小变化超过 6%，复查取景或透视")
        if len(ys) == 4:
            sections = [100 * (b-a) / (ys[3]-ys[0]) for a, b in zip(ys, ys[1:])]
            result.append("头、上身、下身 " + " / ".join(f"{v:.1f}%" for v in sections))
            if front:
                reference_sections = sections
            for label, value, base, limit in zip(("头", "上身", "下身"), sections,
                                                  reference_sections, (2, 3, 3)):
                if abs(value - base) > limit + 1e-9:
                    issues.append(f"{path.name} {label}占比相对正面变化 {value-base:+.1f} 个百分点")
        else:
            result.append("两点检查，未比较站姿三段")
        print(f"  {path.name}  " + "  ".join(result))
    return issues


def check(path, options, seen, *, sheet=False):
    issues = []
    with Image.open(path) as art:
        art.load()
        width, height = art.size
        size = path.stat().st_size
        print(f"{path.name}  {art.format}  {width}×{height}  {size:,} bytes")
        if not sheet and options.square and width != height:
            issues.append("画幅不是 1:1")
        if options.max_bytes is not None and size >= options.max_bytes:
            issues.append(f"文件需小于 {options.max_bytes:,} 字节")
        if sheet:
            expected = "PNG" if path.suffix.lower() == ".png" else "JPEG"
            if art.format != expected:
                issues.append("卡面格式与扩展名不符")
            if width >= height:
                issues.append("默认角色卡应为竖图")
            if art.convert("RGBA").getchannel("A").getextrema() != (255, 255):
                issues.append("默认角色卡需要不透明底色")
            return issues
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
                if any(abs(x - target) > 2 + 1e-9 for x, target in zip(ratios, STANDING_TARGET)):
                    issues.append("某段偏离常规站姿 33/28/39 超过 2 个百分点，请对照定稿复查")
        if not options.cutout:
            return issues
        if art.format != "PNG" or not ("A" in art.getbands() or "transparency" in art.info):
            return issues + ["透明贴纸需要带透明信息的 PNG"]

        if options.poses is not None or options.full_set is not None:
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
    parser.add_argument("images", type=Path, nargs="*")
    parser.add_argument("--full-set", type=Path, metavar="DIR",
                        help="Check five square stickers and one opaque portrait sheet in DIR.")
    parser.add_argument("--compare", type=Path, metavar="POINTS.json",
                        help="Compare manual y-coordinates for the six files in --full-set.")
    parser.add_argument("--square", action="store_true", help="Require a square canvas.")
    parser.add_argument("--cutout", action="store_true", help="Check PNG transparency and outer edges.")
    parser.add_argument("--max-bytes", type=int, help="Strict upper bound on file size in bytes.")
    parser.add_argument("--poses", type=int, metavar="N",
                        help="Expect N distinct square transparent pose PNGs. Exclude the card.")
    parser.add_argument("--landmarks", type=int, nargs=4, metavar=("TOP", "CHIN", "HEM", "SOLE"),
                        help="Compare four manually observed pixel y-coordinates on one front view.")
    args = parser.parse_args()
    if args.compare is not None and args.full_set is None:
        parser.error("--compare 需要同时指定 --full-set DIR。")
    sheet = None
    if args.full_set is not None:
        if args.images or args.poses is not None or args.landmarks is not None or args.cutout or args.square:
            parser.error("--full-set 接受一个目录，可选配 --max-bytes 与 --compare。")
        try:
            stickers, sheet = full_set(args.full_set)
        except (ValueError, OSError) as exc:
            print(f"  CHECK  {exc}")
            return 1
        args.images = [*stickers, sheet]
        args.square = args.cutout = True
    elif not args.images:
        parser.error("请指定图片，或使用 --full-set DIR。")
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
            issues = check(path, args, seen, sheet=path == sheet)
        except (OSError, ValueError, Image.DecompressionBombError) as exc:
            issues = [f"无法读取 {path.name} ({exc})"]
        if issues:
            failed = True
            print("  CHECK  " + " / ".join(issues))
        else:
            print("  OK")
    if sheet is not None and not failed:
        if args.compare is None:
            print("六张文件检查通过。未比较人物比例。请并排核对头身、动作和卡面。")
        else:
            try:
                issues = compare_proportions(args.compare, stickers, sheet)
            except (OSError, ValueError, RecursionError) as exc:
                issues = [f"无法比较比例：{exc}"]
            if issues:
                for issue in issues:
                    print(f"  CHECK  {issue}")
                return 1
            print("六张文件及所填坐标检查通过。请另行目检人物、手势、透视和卡面。")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
