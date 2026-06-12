# yt-snatch

A simple command-line tool to **download YouTube videos (MP4)** or **extract audio as MP3** using Python.

This project is a **CLI wrapper built in Python** on top of **yt-dlp** and **FFmpeg**.  
It simplifies media downloads by providing an interactive interface where users can select format and video quality.

The script uses **yt-dlp** to download media and **FFmpeg** to process and convert files.

---

## Features

* Download YouTube videos as **MP4**
* Extract audio as **MP3**
* Select **video quality** (1080p / 720p / 480p / 360p)
* **Progress bar** during downloads
* Prevents overwriting files by adding `(1)`, `(2)`, etc.
* Validates that the **YouTube URL is valid**
* Automatically creates a `downloads` folder
* **Cross-platform** (Windows, Linux, macOS)

---

## Requirements

* **Python 3.8+**
* Python packages listed in `requirements.txt` (install with `pip install -r requirements.txt`)
* **FFmpeg** (must be installed separately and available in system PATH)

> ⚠️ Note: FFmpeg is **not included** in this project to keep the repository size small. Please install it manually.

---

# Installation

## 1. Install Python dependencies

Install **yt-dlp**:

```bash
pip install yt-dlp
```

---

### 2. Install FFmpeg

1. Download FFmpeg from [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)  
   or [https://www.gyan.dev/ffmpeg/builds/](https://www.gyan.dev/ffmpeg/builds/) (Windows)
2. Extract the archive.
3. Create a folder named `ffmpeg` inside your project.
4. Copy the FFmpeg binaries into the `ffmpeg` folder:
   * Windows: `ffmpeg.exe`, `ffprobe.exe`, `ffplay.exe`
   * Linux/macOS: `ffmpeg`, `ffprobe`, `ffplay` (or the corresponding binaries)

Your project structure should look like this:

```
yt-snatch/
│
├── yt-snatch.py
├── README.md
├── ffmpeg/
│   ├── ffmpeg.exe
│   ├── ffprobe.exe
│   └── ffplay.exe
│
└── downloads/
```

---

# Usage

Run the script:

```bash
python yt-snatch.py
```

Then follow the prompts:

1. Paste a **YouTube video URL**
2. Select:

   * **1** for Video (MP4)
   * **2** for Audio (MP3)
3. If video is selected, choose the **quality**
4. Confirm the download

Example:

```
Video URL: https://youtube.com/...

Select format:
1 - Video (mp4)
2 - Audio (mp3)

Option: 1

Select quality:
1 - 1080p
2 - 720p
3 - 480p
4 - 360p

Option: 2
```

Downloaded files will be saved inside the **downloads** folder.

---

# Output Example

```
downloads/
My Video [720p].mp4
My Video [720p] (1).mp4
My Song.mp3
My Song (1).mp3
```

---

# Notes

* Only **single videos** are supported (playlists are disabled).
* If a file already exists, the script will automatically add a number to avoid overwriting.
* Some videos may not support all resolutions.
