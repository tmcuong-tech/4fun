"""Output helpers."""

from __future__ import annotations


def save_output(content: str, filename: str) -> bool:
    """Save generated content to a file."""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[+] Results saved to: {filename}")
        return True
    except Exception as e:
        print(f"[!] Error saving file: {e}")
        return False

