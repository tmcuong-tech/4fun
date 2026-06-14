import argparse
import os
import yt_dlp

# Argument Parser
parser = argparse.ArgumentParser(
    description="YouTube Video Downloader"
)

parser.add_argument(
    "-l",
    "--link",
    type=str,
    help="YouTube video URL"
)

args = parser.parse_args()

if not args.link:
    parser.print_help()
    exit()

try:
    # Lấy thông tin video
    ydl_opts = {
        "quiet": True,
        "noplaylist": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(args.link, download=False)

        print("\n===== VIDEO INFORMATION =====")
        print("Title       :", info.get("title"))
        print("Uploader    :", info.get("uploader"))
        print("Views       :", info.get("view_count"))
        print("Duration    :", info.get("duration"), "seconds")
        print("Upload Date :", info.get("upload_date"))
        print("=============================\n")

    print("[*] Downloading...")

    # Tải video
    download_opts = {
        "format": "best",
        "outtmpl": "%(title)s.%(ext)s"
    }

    with yt_dlp.YoutubeDL(download_opts) as ydl:
        ydl.download([args.link])

    print("\n[+] Download Completed!")
    print("[+] Saved to:", os.getcwd())

except Exception as e:
    print(f"[-] Error: {e}")