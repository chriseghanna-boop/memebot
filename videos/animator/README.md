# Monster animator

Draws the cartoon with code, so there are no credits or watermarks. `scene.html` holds the artwork and movement, `sound.py` the voice and effects, `lines.json` the words and the pauses between them.

Needs Node with Playwright, ffmpeg, Python with numpy, scipy and soundfile, and `pico2wave` (Ubuntu package `libttspico-utils`) for the stand-in voice.

```
mkdir out
python sound.py out        # sound and word timings
node make.js out           # picture
ffmpeg -i out/silent.mp4 -i out/mix.wav -c:v copy -c:a aac -shortest out/video.mp4
```

To replace the stand-in voice, save one recording per line as `out/voice_ID.wav` (mono 44.1 kHz, IDs are in `lines.json`) and run both steps again. The picture, captions and effects follow the length of the recordings. Fonts: Baloo 2 and Grenze Gotisch, both under the SIL Open Font License.
