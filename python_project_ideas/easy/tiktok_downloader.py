import argparse
import os
import yt_dlp

parser = argparse.ArgumentParser(
    description="TikTok Video Downloader"
)

parser.add_argument(
    "-l",
    "--link",
    type=str,
    help="TikTok video URL"
)

args = parser.parse_args()

if not args.link:
    parser.print_help()
    exit()

try:
    # Lấy thông tin video
    with yt_dlp.YoutubeDL({"quiet": True}) as ydl:
        info = ydl.extract_info(args.link, download=False)

        print("\n===== VIDEO INFORMATION =====")
        print("Title      :", info.get("title"))
        print("Uploader   :", info.get("uploader"))
        print("Duration   :", info.get("duration"), "seconds")
        print("=============================\n")

    print("[*] Downloading...")

    download_opts = {
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        "outtmpl": "%(title)s.%(ext)s"
    }

    with yt_dlp.YoutubeDL(download_opts) as ydl:
        ydl.download([args.link])

    print("\n[+] Download Completed!")
    print("[+] Saved to:", os.getcwd())

except Exception as e:
    print(f"[-] Error: {e}")