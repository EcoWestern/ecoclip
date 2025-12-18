from __future__ import annotations
import argparse
import os
import platform
import shutil
import subprocess
import sys

def _run(cmd: list[str], input_text: str | None = None) -> str:
    p = subprocess.run(
        cmd,
        input=input_text.encode("utf-8") if input_text is not None else None,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode("utf-8", errors="replace").strip() or f"Command failed: {' '.join(cmd)}")
    return p.stdout.decode("utf-8", errors="replace")

def copy_to_clipboard(text: str) -> None:
    system = platform.system().lower()
    if system == "darwin":
        _run(["pbcopy"], input_text=text)
        return
    if system == "windows":
        # Prefer PowerShell to avoid encoding issues
        _run(["powershell", "-NoProfile", "-Command", "Set-Clipboard -Value ([Console]::In.ReadToEnd())"], input_text=text)
        return
    # linux / others
    if shutil.which("xclip"):
        _run(["xclip", "-selection", "clipboard"], input_text=text)
        return
    if shutil.which("xsel"):
        _run(["xsel", "--clipboard", "--input"], input_text=text)
        return
    raise RuntimeError("No clipboard helper found. Install xclip or xsel (Linux).")

def paste_from_clipboard() -> str:
    system = platform.system().lower()
    if system == "darwin":
        return _run(["pbpaste"])
    if system == "windows":
        return _run(["powershell", "-NoProfile", "-Command", "Get-Clipboard -Raw"])
    if shutil.which("xclip"):
        return _run(["xclip", "-selection", "clipboard", "-o"])
    if shutil.which("xsel"):
        return _run(["xsel", "--clipboard", "--output"])
    raise RuntimeError("No clipboard helper found. Install xclip or xsel (Linux).")

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="ecoclip", description="Tiny clipboard helper.")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("copy", help="Read stdin and copy to clipboard.")
    sub.add_parser("paste", help="Print clipboard contents.")
    return p

def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.cmd == "copy":
            text = sys.stdin.read()
            copy_to_clipboard(text)
            return 0
        if args.cmd == "paste":
            sys.stdout.write(paste_from_clipboard())
            return 0
        return 2
    except Exception as e:
        print(f"ecoclip: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
