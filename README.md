# YouTube Downloader

A fast, native Windows desktop app for downloading YouTube videos, audio, and full playlists without compromising on quality. Built in C++20 with Direct2D and DirectWrite, it wraps `yt-dlp`, `ffmpeg`, and a JavaScript runtime (`deno` or `qjs`) in a clean, responsive UI. All the required tools are already included in this release—you can update them later if you want to. 

---

## Screenshots

### normal Mode
<img width="1920" height="1080" alt="Normal mode" src="https://github.com/user-attachments/assets/9572fcef-8a86-4f28-b088-7dab71b17f28" />



### Playlist Mode
<img width="1920" height="1080" alt="Playlist mode" src="https://github.com/user-attachments/assets/7c8edae3-b129-48c9-84b2-470ac9265a71" />


---

## What It Can Do

- **No-compromise download quality** — Pulls the best matching streams and merges/remuxes them cleanly without needlessly re-encoding your video, and embeds thumbnails/cover art and metadata automatically.
- **Video downloads** — Choose **Best available** or pick a specific resolution (`144p`, `240p`, `360p`, `480p`, `720p HD`, `1080p Full HD`, `1440p 2K`, `2160p 4K`, `4320p 8K`) across `.mp4`, `.mkv`, `.mov` (up to 1080p H.264/AAC), and `.webm` (VP9/AV1 + Opus/Vorbis).
- **Audio downloads** — Extract **MP3** (Highest quality VBR, 320, 256, 192, or 128 kbps), **Original** (best audio stream, no re-encode), or **M4A** (AAC, no re-encode) with embedded album art.
- **Full playlist support** — Load a playlist, pick individual videos with **Select all** / **Select none**, track per-item progress (`Queued`, `Downloading`, `Downloaded`, `Skipped`, `Failed`), and see overall `X of Y` completion. Selecting all available videos saves them neatly into a subfolder named after the playlist.
- **Smart file & queue controls** — Pause, resume, skip the current video, or cancel at any time. If files already exist in your destination folder, you can choose to skip already-downloaded items, download again, or cancel.
- **Safe temporary files** — Downloads stage in a `Temp` folder first and are only moved to your destination folder once finished. Partial files are cleaned up automatically if you cancel or close the app.
- **Customizable accent colors** — Pick from built-in presets or use the custom HSV / Hex / Eyedropper color picker (`More colors...`). Your preferences are saved in `settings.json`.

---

## Downloads & Editions

Available in two formats on the [Releases](../../releases) page:

- **All-in-One Installer** — A single setup wizard that lets you choose your architecture (**32-bit**, **64-bit**, or **ARM64**) during installation.
- **Portable ZIPs** — Separate standalone archives for **32-bit (x86)**, **64-bit (x64)**, and **ARM64**. Just extract and run—no installation needed.

---

## Updating the Bundled Tools

The app relies on `yt-dlp`, `ffmpeg`/`ffprobe`, and a JS runtime (`deno` or `qjs`) inside its `Tools` folder. If YouTube changes something or you want newer tool builds, you can drop updated executables straight into that folder yourself:

- **Portable:** Open the `Tools` folder next to the app `.exe`.
- **Installer:** Open:
  ```text
  C:\Users\<you>\AppData\Local\YouTube Downloader\Tools
  ```

### JavaScript Runtime by Architecture (Deno vs. QuickJS)

- **64-bit & ARM64** **only** use **Deno (`deno.exe`)** — do not use QuickJS on these editions.
- **32-bit** **only** uses **QuickJS-NG (`qjs.exe`)** (`--js-runtimes quickjs`), because Deno does not have a 32-bit Windows build.

### Where to Download Each Tool

#### 64-bit (x64)
| File | Source |
| --- | --- |
| `yt-dlp.exe` | [yt-dlp Releases](https://github.com/yt-dlp/yt-dlp/releases) ([Direct latest](https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp.exe)) |
| `deno.exe` | [Deno Releases](https://github.com/denoland/deno/releases) ([Direct x64 zip](https://github.com/denoland/deno/releases/latest/download/deno-x86_64-pc-windows-msvc.zip)) |
| `ffmpeg.exe` & `ffprobe.exe` | [BtbN FFmpeg-Builds](https://github.com/BtbN/FFmpeg-Builds/releases) ([Direct win64 gpl zip](https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip)) or [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) |

#### ARM64
| File | Source |
| --- | --- |
| `yt-dlp.exe` | [yt-dlp Releases](https://github.com/yt-dlp/yt-dlp/releases) ([Direct ARM64](https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp_arm64.exe)) — rename to `yt-dlp.exe` if needed |
| `deno.exe` | [Deno Releases](https://github.com/denoland/deno/releases) ([Direct ARM64 zip](https://github.com/denoland/deno/releases/latest/download/deno-aarch64-pc-windows-msvc.zip)) |
| `ffmpeg.exe` & `ffprobe.exe` | [BtbN FFmpeg-Builds](https://github.com/BtbN/FFmpeg-Builds/releases) ([Direct winarm64 gpl zip](https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-winarm64-gpl.zip)) |

#### 32-bit (x86)
| File | Source | Notes |
| --- | --- | --- |
| `yt-dlp_x86.exe` | [yt-dlp Releases](https://github.com/yt-dlp/yt-dlp/releases) | Keep the exact filename **`yt-dlp_x86.exe`** |
| `qjs.exe` | [QuickJS-NG](https://github.com/quickjs-ng/quickjs) | Download `qjsc-windows-x86.exe` and rename it to **`qjs.exe`** |
| `ffmpeg.exe` & `ffprobe.exe` | [FFmpeg-Builds-Win32](https://github.com/defisym/FFmpeg-Builds-Win32/releases/tag/latest) | Extract both into `Tools` |

### ⚡ Tip: Faster Startup with Portable yt-dlp

For better speed, use the **portable (extracted) version of yt-dlp** instead of the single-file `yt-dlp.exe`. The single-file build unpacks itself on every launch, which adds a delay of a second or more. The portable build is already unpacked, so it starts much faster.

**How to set it up:**

1. Download the portable yt-dlp for your system from the [yt-dlp releases page](https://github.com/yt-dlp/yt-dlp/releases).
2. Extract it.
3. Put the yt-dlp exe **and** its `_internal` folder together in the app's **`Tools`** folder.

**⚠️ Important: file naming matters**

| Version | Download | Name it must have in `Tools` |
|---|---|---|
| **64-bit** | `yt-dlp.exe` | `yt-dlp.exe` |
| **ARM64** | [yt-dlp_arm64.exe](https://github.com/yt-dlp/yt-dlp/releases/download/2026.11.23/yt-dlp_arm64.exe) | **Rename it to `yt-dlp.exe`** |
| **32-bit** | [yt-dlp_x86.exe](https://github.com/yt-dlp/yt-dlp/releases/download/2026.11.23/yt-dlp_x86.exe) | `yt-dlp_x86.exe` (**do not rename**) |

- On **64-bit and ARM64**, the app always looks for `yt-dlp.exe`. For ARM64, rename `yt-dlp_arm64.exe` to `yt-dlp.exe` after downloading.
- On **32-bit**, the app uses `yt-dlp_x86.exe`, so keep that exact name and keep its internals next to it in the `Tools` folder.
- Don't mix versions. Each build of the app should use the yt-dlp that matches its architecture.

**Example `Tools` folder:**

64-bit / ARM64:

```text
Tools\
├── yt-dlp.exe
├── _internal\
├── deno.exe
├── ffmpeg.exe
└── ffprobe.exe
```

32-bit:

```text
Tools\
├── yt-dlp_x86.exe
├── _internal\
├── qjs.exe
├── ffmpeg.exe
└── ffprobe.exe
```

---

# Video Fetching & Loading Speed Comparison
## Good to Know

- **Fetching speed** depends on your internet connection and how fast `yt-dlp` can query YouTube.
- **Playlist loading time** scales with how many videos are in the playlist and its overall size—large playlists naturally take a little longer to populate.
- **Removed or unavailable videos** in a playlist still appear in the playlist view as entries without a thumbnail (and are marked with their status so they don't stall the rest of your downloads).
## Single Video Tests

| Test | My App | Other App |
|---|---:|---:|
| Test 1 | 12.83 sec | 26.84 sec |
| Test 2 | 18.85 sec | 32.72 sec |

## Playlist Test (120 Videos)

| Application | Loading Time |
|---|---:|
| My App | **6.78 sec** |
| Other App | **5 min 12.01 sec+** |

The other application continued loading and eventually failed to load the playlist.
## Why My App Is Faster

### Playlist Loading: 6.78 Seconds vs. 5 Minutes+

My app uses `yt-dlp` to fetch only the lightweight playlist metadata:

- Video titles
- Video durations
- Thumbnail URLs

It does not fully extract every video individually just to display the playlist.

This avoids unnecessary processing. An application that performs full extraction for all 120 videos is doing significantly more work.

The performance advantage could become even greater with larger playlists.
## Testing Methodology

To ensure a fair comparison:

- Same laptop
- Same Wi-Fi connection
- Same video URLs
- Same 120-video playlist URL
- Alternated which application was tested first
- Stopwatch started immediately after pressing Enter and stopped when results appeared
- Repeated tests rather than relying on a single result

## Identical Software Versions

Both applications used:

- **yt-dlp:** `2026.11.23.0`
- **Deno:** `2.9.8`

Same hardware, network, software versions, and test URLs.

## Conclusion

My app demonstrated faster fetching in both single-video tests and a significant improvement in playlist loading. the biggest difference appeared in the 120-video playlist test: **6.78 seconds vs. more than 5 minutes.**

---
## Third-Party Tools

This repository contains only the application source code. The release downloads bundle these tools, each under its own license: [yt-dlp](https://github.com/yt-dlp/yt-dlp) (Unlicense), [FFmpeg](https://ffmpeg.org/) (the bundled builds are GPL), [Deno](https://github.com/denoland/deno) (MIT), and [QuickJS-NG](https://github.com/quickjs-ng/quickjs) (MIT).

---
## License

Licensed under the MIT License, see [LICENSE](LICENSE).

---
## Linux & macOS

- **Linux:** My laptop only has a 128 GB SSD, so I don't have enough space to dual-boot Linux and build/test a Linux version. Feel free to grab the source code and port it for Linux!
- **macOS:** I've never owned or used a Mac, so I can't build or test a macOS version myself. Mac users are totally welcome to take the source code and make a macOS build from it.
