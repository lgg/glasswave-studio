# Development and rendering

## Architecture

Glasswave Studio is a local Flask application with a browser-based player and editor. Python/NumPy perform offline audio analysis; the preview and Playwright Chromium exporter use the same Canvas scene renderer and timestamp-indexed features. FFmpeg and FFprobe handle media normalization, probing and final encoding. No external API or Node.js runtime is required.

- `app.py` — project lifecycle, uploads, media storage, styles, drafts, font resolution and export jobs.
- `analysis.py` — 60 Hz audio features, tempo, transient detection and musical-section estimates.
- `settings.py` — shared design schema, defaults, font inventory.
- `static/scene.js` — deterministic scene drawing, effects and screen-space glass optics.
- `static/studio.js` / `static/main.js` — studio workflow and player.
- `render.py` — offline Chromium frame transport to FFmpeg.
- `tests/` — unit and browser integration tests using synthetic media.

## Rendering and performance

The export renderer streams frames to FFmpeg without writing a frame archive. Final output is H.264 (yuv420p) with stereo AAC from the original music, not the Opus preview. PNG transport avoids intermediate JPEG compression but H.264 is still lossy. Fast JPEG trades intermediate quality for throughput. CPU encoding is the default; optional NVIDIA NVENC is probed and falls back to CPU on failure.

The optics backend supports CPU sampling and optional WebGL2 sampling. Auto compares pixel equivalence and timing, including transfer; when GPU results are slower, unavailable or non-equivalent, CPU is selected. This is a screen-space approximation, not physical ray tracing. The optical scratch canvas is bounded to 1000 pixels on its longest side. Frame transport is bounded to one image; video is streamed over loopback in 64 KiB chunks.

Custom export dimensions must be even, 128–4096 per side, and at most 8,847,360 pixels (approximately 34 MiB for a single RGBA canvas, excluding additional buffers). Each export writes `render-profile.json` in the project directory, with audio-analysis, drawing, video-decode, transport/pipe, encoder completion, background/optics metrics, backend comparison and sampled peak aggregate process-tree RSS. Shared pages can be counted more than once. Long 4K exports and real GPU throughput depend on local hardware.

## Testing

Install the dependencies and Chromium as described in the [quick start](../README.md#quick-start), then run:

```bash
python -m unittest discover -s tests -v
```

The GitHub workflow runs on Windows Server 2022 and covers synthetic analysis, player and Studio interactions, preset persistence and Undo/Redo, media validation, original-pixel preview/PNG parity, rendering and cancellation, audio isolation, and representative Full HD/4K frame profiling. The benchmark logs the actual timings, memory, optical backend choices and sampled JPEG/PNG errors; it is not a guarantee of real-time 4K performance.

Historical implementation and acceptance details are archived under [development](development/initial-studio-audit.md), not part of the end-user guide.
