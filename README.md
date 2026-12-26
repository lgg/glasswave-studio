<div align="center">
  <img src="static/brand/icon.png" width="112" height="112" alt="Glasswave Studio icon" />

  <h1>Glasswave Studio</h1>
  <p><strong>Turn sound into motion.</strong></p>
  <p>Create cinematic audio-reactive music videos with customizable glass effects, dynamic visuals, 4K rendering, and an integrated Liquid Glass music player.</p>

  <p>
    <a href="https://github.com/lgg/glasswave-studio/actions/workflows/ci.yml"><img src="https://github.com/lgg/glasswave-studio/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
    <img src="https://img.shields.io/badge/video-4K%20%2F%2060%20FPS-635bdb?style=flat" alt="4K / 60 FPS">
    <img src="https://img.shields.io/badge/local--first-no%20cloud-256f66?style=flat" alt="Local-first">
  </p>

  <p><a href="#quick-start"><strong>Get started</strong></a> &nbsp;·&nbsp; <a href="#features">Features</a> &nbsp;·&nbsp; <a href="docs/guide.md">User guide</a></p>
</div>

<p align="center">
  <img src="docs/media/studio.png" width="100%" alt="Glasswave Studio video editor with an audio-reactive scene and design controls">
</p>

## Your track. Your visual identity.

Give a single, album release, DJ mix, or music demo a visual identity without building an animation from scratch. Create vertical videos for Reels, TikTok and Shorts, widescreen videos for YouTube, or square visualizers for your feed. Or switch to Player and simply enjoy your music.

## Features

| | |
| --- | --- |
| **Music-driven motion** | Waveforms, spectrum, pulses, glow, ripples and six atmospheric background effects. Tune each effect to bass, mids, highs, onsets or the beat grid. |
| **Auto Dynamics** | Shape the visual intensity over the track, adapting to changes in energy, texture and estimated musical sections. Fine-tune tempo, phase and response. |
| **Optical glass & artwork** | Design translucent cards, refractive edges, lettering, album artwork, progress bars, and optional signatures or logos. |
| **Custom backgrounds** | Use cover art, colors, gradients, your own image or silent looping video, with adjustable framing, blur and color. |
| **Build a signature style** | Start with 10 built-in presets, save reusable custom styles, import/export JSON, undo/redo, and resume saved drafts. |
| **Preview & export** | Full-screen clean preview, effects A/B, clip trimming, PNG frame capture, and MP4 at Full HD, 4K or custom sizes in 30/60 FPS. |
| **Local by design** | No account, API key, subscription, or cloud upload. Everything runs on your computer. |

## Music player included

<p align="center">
  <img src="docs/media/player.png" width="100%" alt="Glasswave Studio's built-in Liquid Glass music player with cover artwork and playback progress">
</p>

A distraction-free player with artwork, soft glass, fullscreen and minimal modes. Drag in a track, listen, and return to the studio whenever you want to make a video.

## Quick start

**Requires:** Python 3.12+, FFmpeg and FFprobe on your PATH, plus a modern browser. Windows is covered by automated CI.

### 1. Download

```bash
git clone https://github.com/lgg/glasswave-studio.git
cd glasswave-studio

```

### 2. Install and launch

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe app.py
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python app.py
```

On Linux, if browser system libraries are missing, use `python -m playwright install --with-deps chromium`.

### 3. Create

Open **[http://127.0.0.1:5000](http://127.0.0.1:5000)** and choose **Player** or **Create Video**.

1. Drop an audio or video file; title, artist and embedded cover are extracted automatically.
2. Select a preset or design your own scene.
3. Preview, choose your aspect ratio and resolution, then export MP4 or save a PNG frame.

| Export | Options |
| --- | --- |
| Aspect ratio | 9:16 · 16:9 · 1:1 · custom |
| Resolution | Full HD · 4K · custom (up to 8.85 megapixels) |
| Frame rate | 30 or 60 FPS |
| Output | H.264 MP4 with AAC audio · PNG still |
| Encoding | CPU by default · optional NVIDIA NVENC with CPU fallback |

Rendering time depends on your machine, resolution and effects. The app binds to localhost by default; it is intended for personal, trusted use.

## More information

- [User guide](docs/guide.md) — controls, styles, keyboard shortcuts, media and storage.
- [Technical documentation](docs/development.md) — architecture, rendering, profiling and tests.
- [Licensing and credits](NOTICE.md)
- [Report an issue](https://github.com/lgg/glasswave-studio/issues)

<p align="center">Made for music makers.</p>
