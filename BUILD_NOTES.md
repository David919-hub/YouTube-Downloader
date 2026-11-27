# YouTube Downloader — Build & Compilation Guide

This document explains how to compile YouTube Downloader for different Windows architectures, including x64, x86 (32-bit), and ARM64.

## Project Files

The following files are required for building the application:

| File                                                 | Description                                       |
| ---------------------------------------------------- | ------------------------------------------------- |
| `youtube_downloader-latest-version-Beta-cleaned.cpp` | Main 64-bit and ARM64 source code                 |
| `youtube_downloader-32bit.cpp`                       | Dedicated 32-bit source code                      |
| `Icons/AppIcon.scale-200.png`                        | High-resolution application icon (2048 px)        |
| `make_icon.py`                                       | Python script for generating the application icon |
| `app.manifest`                                       | Windows DPI-awareness and application manifest    |

Generated build files such as `app.ico`, `app.rc`, resource object files, and compiled executables do not need to be included in the source repository.

## Supported Architectures

| Architecture         | Executable                   | Compiler          |
| -------------------- | ---------------------------- | ----------------- |
| Windows x64          | `YouTubeDownloader.exe`      | MinGW-w64 GCC     |
| Windows x86 (32-bit) | `YouTubeDownloader32.exe`    | MSYS2 MinGW32 GCC |
| Windows ARM64        | `YouTubeDownloaderARM64.exe` | LLVM-MinGW Clang  |

### Windows x64

The standard build targets Windows 10 and Windows 11 64-bit systems.

It can also run on Windows 11 ARM devices through x64 emulation.

**Compiler:** MinGW-w64 GCC

**Compilation standard:** C++20

**Build configuration:**

- Optimized release build (`-O2`)
- Windows GUI subsystem (no console window)
- Static GCC and C++ runtime linking
- Windows application manifest embedded into the executable
- High-resolution application icon embedded into the executable

**Required Windows libraries:**

`gdiplus`, `gdi32`, `user32`, `ole32`, `oleaut32`, `shell32`, `shlwapi`, `comdlg32`, `winhttp`, `comctl32`, `dwmapi`, `uxtheme`, `uuid`, `ws2_32`, `winmm`, and `dxguid`.

### Windows x86 (32-bit)

The 32-bit edition uses a separate source file:

`youtube_downloader-32bit.cpp`

It is intended for older 32-bit Windows systems.

Unlike the 64-bit edition, this build does not use Deno. It uses QuickJS-NG as its JavaScript runtime for yt-dlp.

**Required components:**

- 32-bit MinGW compiler
- 32-bit yt-dlp executable (`yt-dlp_x86.exe`)
- 32-bit FFmpeg and FFprobe
- QuickJS-NG (`qjs.exe`)

The 32-bit yt-dlp executable must retain the exact filename `yt-dlp_x86.exe`.

### Windows ARM64

The ARM64 edition is compiled natively for Windows on ARM.

It uses the same main source file as the standard 64-bit edition:

`youtube_downloader-latest-version-Beta-cleaned.cpp`

**Compiler:** LLVM-MinGW Clang

**Target architecture:** AArch64 Windows

The ARM64 executable is intended for Windows ARM64 devices and is not designed to run natively on standard x64 Windows systems.

## Build Commands (x64 example)

Run these in the project folder with MinGW-w64 GCC (11 or newer) on your PATH.

1. Generate the icon:

```text
python make_icon.py Icons/AppIcon.scale-200.png app.ico
```

2. Create a file named `app.rc` with these two lines:

```text
1 ICON "app.ico"
1 24 "app.manifest"
```

3. Compile the resources and the app:

```text
windres app.rc -O coff -o app_res.o

g++ -std=c++20 -O2 -municode -mwindows youtube_downloader-latest-version-Beta-cleaned.cpp app_res.o -o YouTubeDownloader.exe -lgdiplus -lgdi32 -luser32 -lole32 -loleaut32 -lshell32 -lshlwapi -lcomdlg32 -lwinhttp -lcomctl32 -ldwmapi -luxtheme -luuid -lws2_32 -lwinmm -ldxguid -static -static-libgcc -static-libstdc++ -s
```

**32-bit:** in an MSYS2 MINGW32 shell, use `youtube_downloader-32bit.cpp` and output `YouTubeDownloader32.exe` (same flags).

**ARM64:** use the LLVM-MinGW ARM64 tools (`aarch64-w64-mingw32-clang++` and `aarch64-w64-mingw32-windres`) with the main source file. The flags may need small adjustments for Clang.

## Application Icon and Resources

The application uses a high-resolution PNG source image to generate a multi-resolution Windows `.ico` file.

The icon generation script creates the following sizes:

- 256 × 256
- 128 × 128
- 96 × 96
- 64 × 64
- 48 × 48
- 40 × 40
- 32 × 32
- 24 × 24
- 20 × 20
- 16 × 16

The Windows resource file embeds both the application icon and manifest into the executable.

The manifest provides DPI-awareness settings for sharper rendering across different display scaling configurations.

**Requirements:** Python 3 and Pillow.

## Portable Distribution

The application is designed to be distributed as a portable folder.

Recommended x64 and ARM64 package layout:

```text
YouTubeDownloader/
│
├── YouTubeDownloader.exe
│
└── Tools/
    ├── yt-dlp.exe
    ├── ffmpeg.exe
    ├── ffprobe.exe
    └── deno.exe (optional)
```

For the 32-bit edition:

```text
YouTubeDownloader32/
│
├── YouTubeDownloader32.exe
│
└── Tools/
    ├── yt-dlp_x86.exe
    ├── ffmpeg.exe
    ├── ffprobe.exe
    └── qjs.exe
```

All bundled tools must match the target architecture.

The application executable and its required tools are distributed together to support portable operation.

## Build Verification

After compilation, verify the executable's architecture and dependencies.

The release build should not require separate GCC, C++, or MinGW runtime DLLs.

Windows system libraries and supported Windows API runtime components are provided by the operating system.

Before publishing a release, test the application on a clean Windows installation or virtual machine without development tools installed.

## Release Testing Checklist

- [ ] Application launches without a console window.
- [ ] Application icon displays correctly.
- [ ] DPI scaling works correctly.
- [ ] Required tools are detected.
- [ ] MP4 downloads work.
- [ ] MKV downloads work.
- [ ] MOV downloads work.
- [ ] WEBM downloads work.
- [ ] Original audio downloads work.
- [ ] M4A downloads work.
- [ ] MP3 conversion works.
- [ ] Portable folder works without a compiler installed.

## Notes

- The 64-bit and ARM64 editions share the same main source file.
- The 32-bit edition maintains a separate source file because of its different JavaScript runtime requirements.
- Deno is optional for the standard 64-bit and ARM64 packages.
- QuickJS-NG is required for the 32-bit package.
- The application icon and resource files are generated during the build process.

---

**Project:** YouTube Downloader
**Language:** C++20
**Platform:** Microsoft Windows
**Build types:** x64, x86, ARM64
**Distribution:** Portable Windows application
