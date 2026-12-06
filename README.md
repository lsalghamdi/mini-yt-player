# Mini YouTube Player

For the unlucky ones who have one monitor. Run this program, paste a YouTube link and the video
plays in a small window that stays on top of all your other windows, so you can
watch while you work on something else.

<img width="800" alt="image" src="https://github.com/user-attachments/assets/0b90b8c1-bb39-462e-a384-1d427bf47c67" />

## How to run

You can either run the .exe alone or .py file with some packages.

### Running the .exe file

You can download the `MiniPlayer.exe` from the [Releases page](https://github.com/lsalghamdi/mini-yt-player/releases) and run it without downloading anything else. A small window will show up that will prompt you to paste a YT link.

### Running the .py file

1. Install [Python](https://www.python.org/downloads/), [mpv](https://mpv.io/installation/)
   and yt-dlp (`pip install -U yt-dlp`).
2. Run `python pip_player.py` in the terminal,
   or pass the link directly in the same command:
   `python pip_player.py "https://www.youtube.com/watch?v=..."`

## Controls
| Key | Action |
|-----|--------|
| Space | Pause / play |
| ← / → | Skip back / forward |
| 9 / 0 | Volume down / up |
| F | Fullscreen |
| Q | Close |

Drag the video to move the window. Right-click and drag to resize it.

## Built with
[mpv](https://mpv.io) and [yt-dlp](https://github.com/yt-dlp/yt-dlp).
