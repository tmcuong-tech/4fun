#!/usr/bin/env python3
"""
Convenient Toolkit — menu.py
Central hub for all CLI tools in this project.

Usage:
    python menu.py                         # Interactive menu
    python menu.py --tool backup           # Launch tool directly
    python menu.py --tool sysinfo --args "--short"
    python menu.py --list
    python menu.py --all                   # Hiển thị đầy đủ thông tin
    python menu.py --no-color
"""

import os
import re
import sys
import time
import shlex
import shutil
import subprocess
import platform
import argparse
from pathlib import Path
from typing import Optional

# ── Windows: bật ANSI ngay từ đầu ───────────────────────────────────────────
if platform.system() == "Windows":
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        # ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    except Exception:
        pass
    # Fallback: set env var cho Windows Terminal / ConEmu
    os.environ.setdefault("TERM", "xterm-256color")

# ── Resolve paths ─────────────────────────────────────────────────────────────
# Hỗ trợ 2 layout:
#   Layout A: file đặt trong thư mục con  →  convenient/menu.py
#             PROJECT_ROOT = parent của thư mục chứa file
#   Layout B: file đặt ngay ở project root → menu.py  (hoặc app.py)
#             PROJECT_ROOT = thư mục chứa file

_HERE = Path(__file__).resolve().parent

def _find_project_root() -> Path:
    """
    Tìm project root bằng cách dò ngược từ vị trí file.
    Project root là thư mục chứa ít nhất 2 trong số các thư mục tool.
    """
    _expected = {
        "backup_automation_script",
        "file_convert",
        "system_info_script",
        "video_downloader",
        "video2text",
    }
    # Thử HERE trước (layout B: file đặt ngay root)
    for candidate in (_HERE, _HERE.parent):
        found = sum(1 for d in _expected if (candidate / d).is_dir())
        if found >= 2:
            return candidate
    # Fallback: dùng HERE.parent
    return _HERE.parent

PROJECT_ROOT = _find_project_root()

TOOL_PATHS: dict[str, Path] = {
    "backup":     PROJECT_ROOT / "backup_automation_script" / "backup_automation_script.py",
    "convert":    PROJECT_ROOT / "file_convert"             / "converter.py",
    "sysinfo":    PROJECT_ROOT / "system_info_script"       / "system_info_script.py",
    "downloader": PROJECT_ROOT / "video_downloader"         / "video_downloader.py",
    "video2text": PROJECT_ROOT / "video2text"               / "video2text.py",
}

# ── ANSI colours ──────────────────────────────────────────────────────────────
class C:
    RST  = "\033[0m";  BOLD = "\033[1m";  DIM  = "\033[2m"
    RED  = "\033[31m"; GRN  = "\033[32m"; YLW  = "\033[33m"
    BLU  = "\033[34m"; MGT  = "\033[35m"; CYN  = "\033[36m"
    BRED = "\033[91m"; BGRN = "\033[92m"; BYLW = "\033[93m"
    BBLU = "\033[94m"; BMGT = "\033[95m"; BCYN = "\033[96m"

    @classmethod
    def disable(cls):
        for k in [a for a in vars(cls) if not a.startswith("_")]:
            if isinstance(getattr(cls, k), str):
                setattr(cls, k, "")

def _c(code: str, text: str) -> str:
    return f"{code}{text}{C.RST}"

def bold(t): return _c(C.BOLD, t)
def dim(t):  return _c(C.DIM,  t)
def red(t):  return _c(C.BRED, t)
def grn(t):  return _c(C.BGRN, t)
def ylw(t):  return _c(C.BYLW, t)
def blu(t):  return _c(C.BBLU, t)
def cyn(t):  return _c(C.BCYN, t)
def mgt(t):  return _c(C.BMGT, t)

# ── Terminal helpers ──────────────────────────────────────────────────────────
def tw() -> int:
    return shutil.get_terminal_size((100, 30)).columns

def _vis(s: str) -> int:
    """Độ dài hiển thị sau khi bỏ ANSI."""
    return len(re.sub(r"\033\[[0-9;]*m", "", s))

def _pad(text: str, width: int) -> str:
    return text + " " * max(0, width - _vis(text))

def hline(ch="─", color=C.CYN, w=0) -> str:
    w = w or tw()
    return _c(color, ch * w)

def box_top(w=0, col=C.CYN) -> str:
    w = w or tw(); return _c(col, "╔" + "═"*(w-2) + "╗")

def box_mid(w=0, col=C.CYN) -> str:
    w = w or tw(); return _c(col, "╠" + "═"*(w-2) + "╣")

def box_bot(w=0, col=C.CYN) -> str:
    w = w or tw(); return _c(col, "╚" + "═"*(w-2) + "╝")

def box_row(text="", w=0, col=C.CYN) -> str:
    w     = w or tw()
    inner = w - 4
    body  = _pad(text, inner)
    return _c(col, "║") + "  " + body + "  " + _c(col, "║")

def box_section(title="", w=0, col=C.CYN) -> str:
    """Tạo section header với title"""
    w = w or tw()
    title = f"  {title}  "
    padding = (w - 4 - len(title)) // 2
    line = "═" * padding + title + "═" * (w - 4 - padding - len(title))
    return _c(col, "╠" + line + "╣")

# ── ASCII banner ──────────────────────────────────────────────────────────────
_LOGO_WIDE = [
    (_c(C.BCYN,  r"  ██████╗ ██████╗ ███╗  ██╗██╗   ██╗███████╗███╗  ██╗██╗███████╗███╗  ██╗████████╗")),
    (_c(C.BCYN,  r" ██╔════╝██╔═══██╗████╗ ██║██║   ██║██╔════╝████╗ ██║██║██╔════╝████╗ ██║╚══██╔══╝")),
    (_c(C.BBLU,  r" ██║     ██║   ██║██╔██╗██║██║   ██║█████╗  ██╔██╗██║██║█████╗  ██╔██╗██║   ██║   ")),
    (_c(C.BBLU,  r" ██║     ██║   ██║██║╚████║╚██╗ ██╔╝██╔══╝  ██║╚████║██║██╔══╝  ██║╚████║   ██║   ")),
    (_c(C.BMGT,  r" ╚██████╗╚██████╔╝██║ ╚███║ ╚████╔╝ ███████╗██║ ╚███║██║███████╗██║ ╚███║   ██║   ")),
    (_c(C.BMGT,  r"  ╚═════╝ ╚═════╝ ╚═╝  ╚══╝  ╚═══╝  ╚══════╝╚═╝  ╚══╝╚═╝╚══════╝╚═╝  ╚══╝   ╚═╝  ")),
    "",
    (_c(C.BYLW,  r"  ████████╗ ██████╗  ██████╗ ██╗     ██╗  ██╗██╗████████╗")),
    (_c(C.BYLW,  r"  ╚══██╔══╝██╔═══██╗██╔═══██╗██║     ██║ ██╔╝██║╚══██╔══╝")),
    (_c(C.BGRN,  r"     ██║   ██║   ██║██║   ██║██║     █████╔╝ ██║   ██║   ")),
    (_c(C.BGRN,  r"     ██║   ██║   ██║██║   ██║██║     ██╔═██╗ ██║   ██║   ")),
    (_c(C.BRED,  r"     ██║   ╚██████╔╝╚██████╔╝███████╗██║  ██╗██║   ██║   ")),
    (_c(C.BRED,  r"     ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚═╝  ╚═╝╚═╝   ╚═╝  ")),
]

_LOGO_COMPACT = [
    _c(C.BCYN, r" ██████╗ ████████╗██╗  ██╗"),
    _c(C.BCYN, r"██╔════╝ ╚══██╔══╝██║ ██╔╝"),
    _c(C.BBLU, r"██║         ██║   █████╔╝  "),
    _c(C.BMGT, r"██║         ██║   ██╔═██╗  "),
    _c(C.BRED, r"╚██████╗    ██║   ██║  ██╗ "),
    _c(C.BRED, r" ╚═════╝    ╚═╝   ╚═╝  ╚═╝ "),
    "",
    _c(C.BYLW, " Convenient Toolkit"),
]

def print_banner(animate=True):
    w    = tw()
    logo = _LOGO_WIDE if w >= 90 else _LOGO_COMPACT
    print()
    for line in logo:
        print(line)
        if animate:
            time.sleep(0.025)
    sub  = "[ Convenient CLI Toolkit  •  All tools in one place ]"
    ver  = "v1.0.0"
    print()
    print(" " * max(0, (w - len(sub)) // 2) + _c(C.BOLD + C.BYLW, sub))
    print(" " * max(0, (w - len(ver)) // 2) + dim(ver))
    print()

# ── Tool registry ─────────────────────────────────────────────────────────────
TOOLS = [
    {
        "key": "1", "id": "backup",
        "name": "Backup Automation",
        "desc": "Backup files/dirs with date-stamp, pattern filter, zip compression",
        "icon": "\U0001f4be", "color": C.BCYN,
        "example": "python backup_automation_script.py -f ./src -p ./backups -r -k",
        "deps": ["os", "shutil", "zipfile"],
        "features": ["Incremental backup", "Zip compression", "Pattern filtering", "Retention policy"],
    },
    {
        "key": "2", "id": "convert",
        "name": "File Converter",
        "desc": "Convert PDF, DOCX, PPTX, TXT, MD, MP3, WAV and more",
        "icon": "\U0001f504", "color": C.BGRN,
        "example": "python converter.py -f document.txt -o pdf -p ./output",
        "deps": ["pypandoc", "pillow", "pydub"],
        "features": ["Document conversion", "Image format", "Audio conversion", "Batch processing"],
    },
    {
        "key": "3", "id": "sysinfo",
        "name": "System Info",
        "desc": "Neofetch-style: CPU, GPU, RAM, Disk, Battery and more",
        "icon": "\U0001f5a5", "color": C.BBLU,
        "example": "python system_info_script.py --short",
        "deps": ["psutil", "GPUtil", "wmi (Windows)"],
        "features": ["CPU info", "GPU detection", "Memory usage", "Disk space", "Battery status"],
    },
    {
        "key": "4", "id": "downloader",
        "name": "Video Downloader",
        "desc": "Download YouTube/web videos at highest quality via yt-dlp",
        "icon": "\U0001f4e5", "color": C.BYLW,
        "example": 'python video_downloader.py -u "https://youtu.be/xxx" -p ./videos',
        "deps": ["yt-dlp", "requests"],
        "features": ["Multi-site support", "Quality selection", "Audio extraction", "Playlist download"],
    },
    {
        "key": "5", "id": "video2text",
        "name": "Video to Text (Whisper)",
        "desc": "Transcribe video/audio to TXT, MD or SRT using faster-whisper",
        "icon": "\U0001f399", "color": C.BMGT,
        "example": "python video2text.py -f video.mp4 --subtitle --timestamps",
        "deps": ["faster-whisper", "ffmpeg-python"],
        "features": ["Speech recognition", "Subtitle generation", "Multi-language", "Timestamp support"],
    },
]

def _status(tool_id: str) -> str:
    return grn("●") if TOOL_PATHS[tool_id].exists() else red("○")

def _check_deps(deps: list) -> str:
    """Kiểm tra dependencies"""
    missing = []
    for dep in deps:
        try:
            __import__(dep.split()[0])  # Handle "wmi (Windows)"
        except ImportError:
            missing.append(dep)
    if missing:
        return red(f"Missing: {', '.join(missing)}")
    return grn("All dependencies OK")

# ── Menu ──────────────────────────────────────────────────────────────────────
def print_menu():
    w = tw()
    print(box_top(w))
    print(box_row(_c(C.BOLD + C.BCYN, "  MAIN MENU"), w))
    print(box_row(dim("  Pick a number and press Enter"), w))
    print(box_mid(w))

    for t in TOOLS:
        key  = _c(C.BOLD + t["color"], f"  [{t['key']}]")
        name = _c(C.BOLD + t["color"], t["name"])
        row1 = f"{key}  {_status(t['id'])}  {t['icon']}  {name}"
        row2 = f"         {dim(t['desc'])}"
        print(box_row(row1, w))
        print(box_row(row2, w))
        print(box_row("", w))

    print(box_mid(w))
    print(box_row(f"  {_c(C.BOLD+C.BYLW,'[h]')}  {dim('?')}  {chr(0x1f4d6)}  {ylw('Help / show all tool paths')}", w))
    print(box_row(f"  {_c(C.BOLD+C.BCYN,'[a]')}  {dim('*')}  {chr(0x1f4c4)}  {cyn('Show all details (-a/--all)')}", w))
    print(box_row(f"  {_c(C.BOLD+C.BBLU,'[s]')}  {dim('o')}  {chr(0x1f5a5)}  {blu('Quick system info')}", w))
    print(box_row(f"  {_c(C.BOLD+C.BRED,'[q]')}  {dim('x')}  {chr(0x1f6aa)}  {red('Quit')}", w))
    print(box_bot(w))
    print()
    print(f"  {grn('●')} script found    {red('○')} script not found")
    print(f"  {dim('Project root:')} {PROJECT_ROOT}")
    print()

# ── Find tool ─────────────────────────────────────────────────────────────────
def find_tool(q: str) -> Optional[dict]:
    q = q.strip().lower()
    for t in TOOLS:
        if t["key"] == q or t["id"] == q:
            return t
    return None

# ── Launch ────────────────────────────────────────────────────────────────────
def launch_tool(tool: dict, extra_args: list[str] | None = None):
    path = TOOL_PATHS[tool["id"]]
    w    = tw()

    if not path.exists():
        print()
        print(red(f"  ✗  Script not found:"))
        print(f"     {path}")
        print()
        print(f"  {dim('Expected layout:')}")
        print(f"  {dim(str(PROJECT_ROOT) + chr(92) + '<tool_folder>' + chr(92) + '<script>.py')}")
        print()
        input(dim("  [ Press Enter to go back ] "))
        return

    if extra_args is None:
        print()
        print(hline("═", C.BCYN, w))
        print(_c(C.BOLD + tool["color"], f"  {tool['icon']}  {tool['name']}"))
        print(hline("─", C.DIM, w))
        print(f"  {dim('Path   :')} {path}")
        print(f"  {dim('Example:')} {ylw(tool['example'])}")
        print(hline("─", C.DIM, w))
        print()
        raw = input(
            f"  {cyn('$')} python {path.name} {ylw('[args — Enter = show help]')}: "
        ).strip()
        print()
        try:
            extra_args = shlex.split(raw) if raw else ["-h"]
        except ValueError:
            extra_args = raw.split() if raw else ["-h"]

    cmd = [sys.executable, str(path)] + extra_args
    print(hline("─", C.DIM, w))
    print(dim(f"  > {' '.join(str(a) for a in cmd)}"))
    print(hline("─", C.DIM, w))
    print()

    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        print()
        print(ylw("  ⏹  Interrupted."))
    except Exception as e:
        print(red(f"  ✗  {e}"))

    print()
    input(dim("  [ Press Enter to return to menu ] "))

# ── Quick sysinfo ─────────────────────────────────────────────────────────────
def quick_sysinfo():
    path = TOOL_PATHS["sysinfo"]
    w    = tw()
    print()
    print(hline("═", C.BBLU, w))
    print(_c(C.BOLD + C.BBLU, "  Quick System Info"))
    print(hline("─", C.DIM, w))
    if path.exists():
        subprocess.run([sys.executable, str(path), "--short"])
    else:
        print(red(f"  ✗  Not found: {path}"))
    print()
    input(dim("  [ Press Enter ] "))

# ── Help overview ─────────────────────────────────────────────────────────────
def print_help_overview():
    w = tw()
    print()
    print(box_top(w))
    print(box_row(_c(C.BOLD + C.BCYN, "  ALL TOOLS"), w))
    print(box_mid(w))
    for t in TOOLS:
        path = TOOL_PATHS[t["id"]]
        st   = _status(t["id"])
        print(box_row(f"  {st}  {t['icon']}  {_c(C.BOLD+t['color'], t['name'])}", w))
        print(box_row(f"      {dim(t['desc'])}", w))
        print(box_row(f"      {dim('path   :')} {str(path)}", w))
        print(box_row(f"      {dim('example:')} {ylw(t['example'])}", w))
        print(box_row("", w))
    print(box_bot(w))
    print()

# ── Show all details (NEW) ─────────────────────────────────────────────────────
def print_all_details():
    """Hiển thị đầy đủ thông tin tất cả tools"""
    w = tw()
    print()
    print(box_top(w))
    print(box_row(_c(C.BOLD + C.BCYN, "  COMPLETE TOOL INFORMATION"), w))
    print(box_row(dim(f"  Project root: {PROJECT_ROOT}"), w))
    print(box_bot(w))
    print()

    for i, t in enumerate(TOOLS, 1):
        path = TOOL_PATHS[t["id"]]
        exists = path.exists()
        
        # Tool header
        print(hline("═", t["color"], w))
        status = grn("[INSTALLED]") if exists else red("[MISSING]")
        print(_c(t["color"], f"  {t['icon']}  [{t['key']}] {t['name']}  {status}"))
        print(hline("─", C.DIM, w))
        
        # Basic info
        print(f"  {bold('ID:')}          {t['id']}")
        print(f"  {bold('Description:')} {t['desc']}")
        print()
        
        # Path info
        path_status = grn("✓ Found") if exists else red("✗ Not found")
        print(f"  {bold('Path:')}        {path}")
        print(f"  {bold('Status:')}       {path_status}")
        print()
        
        # Dependencies
        print(f"  {bold('Dependencies:')}")
        for dep in t["deps"]:
            try:
                __import__(dep.split()[0])
                print(f"    {grn('✓')} {dep}")
            except ImportError:
                print(f"    {red('✗')} {dep} {red('(not installed)')}")
        print()
        
        # Features
        print(f"  {bold('Features:')}")
        for feat in t["features"]:
            print(f"    {cyn('•')} {feat}")
        print()
        
        # Example usage
        print(f"  {bold('Example:')}")
        print(f"    {ylw(t['example'])}")
        print()
        
        # Separator between tools
        if i < len(TOOLS):
            print(dim("  " + "─" * (w - 4)))
            print()

    print(hline("═", C.CYN, w))
    print()

# ── Clear ─────────────────────────────────────────────────────────────────────
def clear():
    os.system("cls" if platform.system() == "Windows" else "clear")

# ── Boot splash ───────────────────────────────────────────────────────────────
def boot_splash():
    steps = [
        (C.DIM  + C.CYN,  "  [■□□□□□□□□□]  Initialising …"),
        (C.CYN,            "  [■■■□□□□□□□]  Loading registry …"),
        (C.BCYN,           "  [■■■■■□□□□□]  Checking paths …"),
        (C.BGRN,           "  [■■■■■■■■□□]  Setting up env …"),
        (C.BGRN + C.BOLD,  "  [■■■■■■■■■■]  Ready!"),
    ]
    for col, msg in steps:
        sys.stdout.write(_c(col, msg) + "\n")
        sys.stdout.flush()
        time.sleep(0.15)

    # Show path resolution result
    found = sum(1 for p in TOOL_PATHS.values() if p.exists())
    print()
    print(f"  {dim('Project root :')} {PROJECT_ROOT}")
    print(f"  {dim('Scripts found:')} {grn(str(found))}/{len(TOOL_PATHS)}")
    print()
    time.sleep(0.3)

# ── Interactive loop ──────────────────────────────────────────────────────────
def interactive():
    first = True
    while True:
        clear()
        print_banner(animate=first)
        first = False
        print_menu()

        try:
            choice = input(
                f"  {cyn('root@toolkit')}:{blu('~')}$ "
            ).strip().lower()
        except (KeyboardInterrupt, EOFError):
            print()
            sys.exit(0)

        if choice in ("q", "quit", "exit", ""):
            clear()
            print(grn("\n  Bye! Stay productive. 🚀\n"))
            sys.exit(0)
        elif choice == "s":
            quick_sysinfo()
        elif choice == "h":
            clear()
            print_help_overview()
            input(dim("  [ Press Enter ] "))
        elif choice == "a":
            clear()
            print_all_details()
            input(dim("  [ Press Enter ] "))
        else:
            tool = find_tool(choice)
            if tool:
                launch_tool(tool)
            else:
                print(red(f"\n  Unknown: '{choice}' — type 1-5, h, a, s, or q"))
                time.sleep(1.2)

# ── CLI (non-interactive) ─────────────────────────────────────────────────────
def cli_entry():
    ap = argparse.ArgumentParser(
        prog=Path(__file__).name,
        description="Convenient Toolkit — central hub for all CLI tools",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
examples:
  python menu.py
  python menu.py --list
  python menu.py --all
  python menu.py --tool backup
  python menu.py --tool sysinfo --args "--short"
  python menu.py --no-color --all
        """,
    )
    ap.add_argument("--tool",     metavar="ID",   help="Tool id or number (backup/convert/sysinfo/downloader/video2text)")
    ap.add_argument("--args",     metavar="ARGS", help="Arguments for the tool (quoted string)")
    ap.add_argument("--list",     action="store_true", help="List all tools and their paths (brief)")
    ap.add_argument("-a", "--all", action="store_true", help="Show complete information for all tools")
    ap.add_argument("--no-color", action="store_true", help="Disable ANSI colours")
    ns = ap.parse_args()

    if ns.no_color:
        C.disable()

    if ns.all:
        print_all_details()
        sys.exit(0)

    if ns.list:
        print()
        print(bold(cyn("  Convenient Toolkit — available tools")))
        print(f"  {dim('Project root:')} {PROJECT_ROOT}\n")
        for t in TOOLS:
            path = TOOL_PATHS[t["id"]]
            st   = _status(t["id"])
            ok   = grn("found  ") if path.exists() else red("MISSING")
            print(f"  {st}  [{t['key']}] {_c(C.BOLD+t['color'], t['id'])}  —  {t['name']}")
            print(f"       {ok}  {dim(str(path))}")
            print()
        sys.exit(0)

    if ns.tool:
        tool = find_tool(ns.tool)
        if not tool:
            print(red(f"\n  Unknown tool: '{ns.tool}'"))
            print(f"  Valid ids: {', '.join(t['id'] for t in TOOLS)}\n")
            sys.exit(1)
        extra = shlex.split(ns.args) if ns.args else None
        launch_tool(tool, extra_args=extra)
        sys.exit(0)

    # No args → interactive
    clear()
    boot_splash()
    interactive()


if __name__ == "__main__":
    try:
        cli_entry()
    except KeyboardInterrupt:
        print()
        print(ylw("  Aborted."))
        print()
        sys.exit(0)