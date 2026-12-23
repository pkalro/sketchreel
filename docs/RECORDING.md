# Recording a video with Sketchreel

This is the workflow used for the *First Principles Engineer* videos. You narrate live while the board draws, so picture and voice are recorded together and stay in sync.

## 1. Prepare the script

- Put every spoken sentence in a `say "…"` line, one breath each (about 20 words or fewer), just before the visuals it goes with.
- Put `beat` before a reveal you want to land on a specific word; Present mode waits for one extra press there.
- Run `python3 tools/validate.py your.sketch` and fix overlaps, edge warnings and small text.

## 2. Present

1. Press **Present** and choose **Line by line**. Turn on **Show my narration** for the teleprompter.
2. Press Space (or click, or your clicker's Next) to start each line. Read it while it draws.
   - If a line is still drawing, the teleprompter says so and Space is ignored, so you can't skip ahead by accident.
   - At the end of a scene it waits for you before clearing the board.
3. Keys: Space / Enter / PageDown = next · → next scene · ← / PageUp restart the scene · Shift+← previous scene · Home first scene · P pause · Esc exit.

## 3. Record screen and voice in one take

- **macOS:** QuickTime Player → File → New Screen Recording (⌘⇧5) → Options → choose your microphone. Record only the board area if you like.
- **Any OS:** OBS Studio with a Window or Display Capture plus your microphone.
- Record at 1080p. Do a 20-second test first and listen back.

## 4. Clean up and edit

- **Audio:** keep it in the video file, or export it and clean it (Audacity: noise reduction, high-pass around 80 Hz; or a speech enhancer), keeping the same length so it lines up.
- **DaVinci Resolve:** put the recording on the timeline, replace the audio with the cleaned track if you made one, trim mistakes. On the Deliver page use H.264 MP4, 1920×1080, and Normalize Audio to YouTube's −14 LUFS.

## 5. Publish

Copy the narration with timings (Export menu) to build chapters and captions. Upload captions with YouTube's Auto-sync and your narration text.
