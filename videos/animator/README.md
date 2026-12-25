# Monster animator

Draws the cartoon with code, so there are no credits or watermarks. `scene.html` holds the artwork and movement, `sound.py` the voice and effects, `lines.json` the words and their start times.

Needs Node with Playwright, ffmpeg, Python with numpy, scipy and soundfile, and `pico2wave` (Ubuntu package `libttspico-utils`) for the stand-in voice.

```
mkdir out
python sound.py out        # sound and word timings
node make.js out           # picture
ffmpeg -i out/silent.mp4 -i out/mix.wav -c:v copy -c:a aac -shortest out/video.mp4
```

Put your own recordings in `out/voice1.wav` to `voice6.wav` (one per line, mono 44.1 kHz) and run it again to replace the stand-in voice. Fonts: Baloo 2 and Grenze Gotisch, both under the SIL Open Font License.
