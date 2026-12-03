#!/usr/bin/env python3
"""Inventory media files with measured specs (ffprobe for video, PIL for images).

Usage:
    python3 inventory.py <dir> [<dir> ...] --out <catalog.csv>

Writes a UTF-8-BOM CSV with columns: filename, kind, spec, size MB, original path,
readable-name flag. Never moves or renames anything.
Verified 2026-12-02 in this VM against workspace/imagine_media and
workspace/user/media_library. Hidden folders such as .thumbnails are skipped,
because their files are derived video thumbnails, not separate assets.
"""
import argparse, csv, json, pathlib, subprocess, sys

def probe_video(p):
    try:
        out = subprocess.check_output(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height,r_frame_rate",
             "-show_entries", "format=duration", "-of", "json", str(p)],
            text=True, timeout=15)
        j = json.loads(out)
        s = j["streams"][0] if j.get("streams") else {}
        dur = float(j.get("format", {}).get("duration", 0) or 0)
        fr = s.get("r_frame_rate", "0/1")
        try:
            a, b = fr.split("/")
            fps = round(float(a) / float(b)) if float(b) else 0
        except Exception:
            fps = 0
        aout = subprocess.check_output(
            ["ffprobe", "-v", "error", "-select_streams", "a",
             "-show_entries", "stream=codec_name", "-of", "csv=p=0", str(p)],
            text=True, timeout=15)
        audio = "有" if aout.strip() else "无"
        return f"{s.get('width')}x{s.get('height')} · {round(dur, 1)}s · {fps}fps · 音轨{audio}"
    except Exception:
        return "探测失败"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    try:
        from PIL import Image
    except ImportError:
        sys.exit("Pillow is required for image sizes: pip install Pillow")
    rows = []
    for base in args.dirs:
        root = pathlib.Path(base).expanduser()
        base_root = root
        while base_root.name not in ("workspace",) and base_root.parent != base_root:
            base_root = base_root.parent
        for p in sorted(root.rglob("*")):
            if not p.is_file() or p.suffix.lower() in (".json", ".md"):
                continue
            if any(part.startswith(".") for part in p.relative_to(root).parts):
                continue  # skip hidden dirs such as .thumbnails (derived files, not assets)
            ext = p.suffix.lower()
            if ext in (".mp4", ".mov"):
                kind, spec = "视频", probe_video(p)
            elif ext in (".png", ".jpg", ".jpeg", ".webp"):
                try:
                    with Image.open(p) as im:
                        spec = f"{im.width}x{im.height}"
                except Exception:
                    spec = "?"
                kind = "图片"
            else:
                continue
            try:
                rel = str(p.relative_to(base_root))
            except ValueError:
                rel = str(p)
            rows.append({
                "文件名": p.name, "类型": kind, "规格": spec,
                "大小MB": round(p.stat().st_size / 1048576, 2),
                "原路径": rel,
                "可读命名": "是" if not p.name.startswith("media-generation") else "否(生成器乱码名)",
            })
    with open(args.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["文件名", "类型", "规格", "大小MB", "原路径", "可读命名"])
        w.writeheader()
        w.writerows(rows)
    print(f"inventoried {len(rows)} files -> {args.out}")

if __name__ == "__main__":
    main()
