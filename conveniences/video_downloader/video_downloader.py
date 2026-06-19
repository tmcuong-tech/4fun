#!/usr/bin/env python3

import sys
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("[!] yt-dlp chưa được cài. Chạy: pip install yt-dlp")
    sys.exit(1)


# ─── Help ─────────────────────────────────────────────────────────────────────

HELP_TEXT = """
╔══════════════════════════════════════════════════════════════╗
║                   Video Downloader — yt-dlp                  ║
║        Download video(s) at highest available quality        ║
╚══════════════════════════════════════════════════════════════╝

USAGE
  python video_downloader.py -u <URL> [URL2] [URL3] ... [OPTIONS]

OPTIONS
  -u, --url <URL...>     1 hoặc nhiều link video cần tải (cách nhau bằng dấu cách)
  -p, --path <DIR>       Thư mục lưu video    (default: thư mục đang thực thi)
  -h, --help             Hiện hướng dẫn sử dụng

QUALITY
  Luôn tự động chọn chất lượng video + audio cao nhất mà nền tảng
  cung cấp (video và audio được tải riêng rồi ghép lại bằng FFmpeg).

EXAMPLES
  # Tải 1 video, lưu vào thư mục hiện tại
  python video_downloader.py -u "https://www.youtube.com/watch?v=xxxx"

  # Tải nhiều video cùng lúc
  python video_downloader.py -u "https://youtu.be/aaa" "https://youtu.be/bbb" "https://youtu.be/ccc"

  # Tải và lưu vào thư mục chỉ định (Linux/macOS)
  python video_downloader.py -u "https://youtu.be/xxxx" -p ./videos

  # Tải và lưu vào thư mục chỉ định (Windows)
  python video_downloader.py -u "https://youtu.be/xxxx" -p "D:\\Videos\\Download"

INSTALL
  pip install yt-dlp
  (cần cài FFmpeg và thêm vào PATH để ghép video/audio chất lượng cao)
"""


# ─── Argument Parser (manual, hỗ trợ nhiều URL sau -u) ────────────────────────

def parse_args(argv: list) -> dict:
    args = {
        "urls": [],
        "path": None,
    }

    i = 0
    while i < len(argv):
        arg = argv[i]

        if arg in ("-h", "--help"):
            print(HELP_TEXT)
            sys.exit(0)

        elif arg in ("-u", "--url"):
            i += 1
            if i >= len(argv) or argv[i].startswith("-"):
                error("--url cần ít nhất 1 đường link")
            # Gom tất cả token tiếp theo không phải là option làm URL
            while i < len(argv) and not argv[i].startswith("-"):
                args["urls"].append(argv[i])
                i += 1
            continue  # i đã được cập nhật trong vòng while ở trên

        elif arg in ("-p", "--path"):
            i += 1
            if i >= len(argv):
                error("--path cần 1 giá trị")
            args["path"] = argv[i]

        else:
            error(f"Tham số không hợp lệ: '{arg}'. Dùng -h để xem hướng dẫn.")

        i += 1

    if not args["urls"]:
        error("Phải cung cấp ít nhất 1 URL qua -u/--url. Dùng -h để xem hướng dẫn.")

    return args


def error(msg: str) -> None:
    print(f"[!] Lỗi: {msg}")
    sys.exit(1)


# ─── Output dir ────────────────────────────────────────────────────────────────

def resolve_output_dir(path_arg: str | None) -> Path:
    out_dir = Path(path_arg).expanduser().resolve() if path_arg else Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


# ─── Progress hook ──────────────────────────────────────────────────────────────

def progress_hook(d: dict) -> None:
    if d.get("status") == "downloading":
        pct   = d.get("_percent_str", "").strip()
        speed = d.get("_speed_str", "").strip()
        eta   = d.get("_eta_str", "").strip()
        print(f"\r    {pct:>8}  |  {speed:>12}  |  ETA {eta:>6}   ", end="", flush=True)
    elif d.get("status") == "finished":
        print("\n    [+] Đã tải xong, đang xử lý/ghép file...")


# ─── Download ────────────────────────────────────────────────────────────────

def download_one(url: str, out_dir: Path) -> bool:
    ydl_opts = {
        # Chọn video chất lượng cao nhất + audio chất lượng cao nhất rồi ghép lại;
        # nếu nền tảng không cho tải riêng video/audio thì lấy bản tổng hợp tốt nhất.
        "format":              "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        "outtmpl":             str(out_dir / "%(title)s.%(ext)s"),
        "windows_filenames":   True,   # đảm bảo tên file hợp lệ trên cả Windows lẫn Linux
        "noplaylist":          True,   # nếu link là 1 video trong playlist, chỉ tải video đó
        "retries":             3,
        "progress_hooks":      [progress_hook],
        "quiet":                False,
        "no_warnings":          False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        return True
    except Exception as e:
        print(f"\n[!] Tải thất bại '{url}': {e}")
        return False


# ─── Main ─────────────────────────────────────────────────────────────────────

def main() -> None:
    args    = parse_args(sys.argv[1:])
    out_dir = resolve_output_dir(args["path"])
    urls    = args["urls"]

    print("=" * 60)
    print("  Video Downloader — yt-dlp")
    print("=" * 60)
    print(f"  Số lượng video : {len(urls)}")
    print(f"  Lưu vào        : {out_dir}")
    print(f"  Chất lượng     : Cao nhất có thể")
    print("=" * 60)

    success, failed = 0, 0
    for idx, url in enumerate(urls, start=1):
        print(f"\n[{idx}/{len(urls)}] {url}")
        if download_one(url, out_dir):
            success += 1
            print("    [+] Thành công")
        else:
            failed += 1

    print("\n" + "=" * 60)
    print(f"[+] Hoàn tất: {success} thành công, {failed} thất bại")
    print("=" * 60)

    if failed and not success:
        sys.exit(1)


if __name__ == "__main__":
    main()