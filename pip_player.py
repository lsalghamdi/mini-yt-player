#!/usr/bin/env python3
import os
import shutil
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox, simpledialog

# window settings: size and position (bottom-right corner, 20px margin)
WIDTH, HEIGHT = 480, 270
GEOMETRY = f"{WIDTH}x{HEIGHT}-20-20"

NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
TOOLS_DIR = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "MiniPlayer")


def error(msg):
    root = tk.Tk()
    root.withdraw()
    messagebox.showerror("Mini YouTube Player", msg)
    root.destroy()
    sys.exit(1)


def find_tool(name):
    """Return the path to name.exe: bundled copy first, then PATH."""
    bundle_dir = getattr(sys, "_MEIPASS", None)
    if bundle_dir:
        bundled = os.path.join(bundle_dir, f"{name}.exe")
        if os.path.exists(bundled):
            os.makedirs(TOOLS_DIR, exist_ok=True)
            target = os.path.join(TOOLS_DIR, f"{name}.exe")
            # mpv: refresh if the bundled one is newer; yt-dlp: keep the
            # self-updated copy once it exists
            if not os.path.exists(target) or (
                name == "mpv" and os.path.getsize(target) != os.path.getsize(bundled)
            ):
                shutil.copy2(bundled, target)
            return target
    return shutil.which(name)


def ask_for_url():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    url = simpledialog.askstring("Mini YouTube Player", "Paste a YouTube link:", parent=root)
    root.destroy()
    return (url or "").strip()


def main():
    mpv = find_tool("mpv")
    ytdlp = find_tool("yt-dlp")
    if not mpv:
        error("mpv.exe not found.")
    if not ytdlp:
        error("yt-dlp.exe not found.")

    if getattr(sys, "_MEIPASS", None):
        subprocess.Popen([ytdlp, "-U"], creationflags=NO_WINDOW,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    url = sys.argv[1] if len(sys.argv) > 1 else ask_for_url()
    if not url:
        return

    subprocess.Popen([
        mpv,
        url,
        "--ontop",
        f"--geometry={GEOMETRY}",
        "--autofit-larger=480x270",
        "--no-border",
        f"--script-opts=ytdl_hook-ytdl_path={ytdlp}",
        "--ytdl-format=bestvideo[height<=720]+bestaudio/best",
        "--keep-open=no",
    ])


if __name__ == "__main__":
    main()