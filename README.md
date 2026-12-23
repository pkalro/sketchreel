# Sketchreel

**Write a script. Get a hand-drawn whiteboard animation. Present it live while you narrate.**

Sketchreel is a single-file web app for making Excalidraw-style explainer videos for YouTube. You describe each scene in a tiny text language, and Sketchreel draws it on a 1920×1080 board: strokes draw themselves, text writes on, arrows grow, things pop, morph and glow. Then you press **Present** and read your narration from a built-in teleprompter while you screen-record the board.

It was built to make the videos on the *First Principles Engineer* channel ("Hard ideas, drawn from zero"), and both full videos ship as examples.

![Sketchreel editor](docs/img/app.png)

## Quick start

No install, no build step.

1. Download or clone this repo.
2. Open `index.html` in Chrome, Edge, Firefox or Safari.
3. Pick a script from **Examples…**, press **Play all**, then try **Present**.

Fonts (Google Fonts) and the hand-drawn stroke library (rough.js from jsDelivr) load from CDNs. Offline, Sketchreel still runs with fallback fonts and a built-in stroke shim.

To serve it locally instead of opening the file:

```bash
python3 -m http.server 8000   # then open http://localhost:8000
```

## A script looks like this

```text
wpm 160
board dark

scene "Easy to check, hard to solve" font hand bg grid
say "Checking a Sudoku takes seconds."
text chk "CHECK: seconds" at 520 200 size 96 color green
say "Solving one from scratch? That's the hard part."
text slv "SOLVE: ???" at 1400 200 size 96 color red
beat
box grid at 960 620 420 420 dur 1.2
pop slv
```

- One command per line; `#` starts a comment.
- A line starting with `+` runs at the same time as the line before it.
- `at X Y` is the centre of the thing; the board is 1920×1080.
- Give things ids, then animate them later: `pop`, `move`, `morph`, `highlight`, `erase`, `zoom`…
- `say "…"` lines are your narration. They drive timing, the teleprompter and the exported narration.

The full language reference is in [docs/LANGUAGE.md](docs/LANGUAGE.md). In the app, the **Commands** tab lists every command with examples, and the editor has autocomplete, signature help, live error checking with "did you mean…?", and a ⌘K / Ctrl+K command palette.

## What's in the box

- **About 50 commands:** scenes and boards (light/dark, grid/dots, fonts per scene, transitions), text and lists, shapes, arrows and icons, graphs, maps and charts, emphasis (highlight, circle, underline, pulse, shake, glitch, sparks), camera (zoom, pan), layout helpers (`right-of`, `below`), narration (`say`, `beat`, `mark`, `wpm`), and brand elements.
- **Editor:** syntax highlighting, autocomplete, per-scene controls (font, board, background, hold), a timeline with scene thumbnails, undo, multiple projects saved in your browser.
- **Present mode** for recording, with three pacing modes:
  - **Line by line** (default): each `say` line waits for you to press Space, so the drawing always matches your voice. A teleprompter strip shows the current and next line, and tells you when a line is still drawing.
  - **Scene by scene**, or **auto** (timed to your words-per-minute).
  - Keys: Space / Enter / PageDown / click = next · → next scene · ← / PageUp restart scene · Shift+← previous scene · Home · P pause · ? help · Esc exit. Most presentation clickers work out of the box.
- **Export:** copy or download the script (`.sketch`), copy the narration with timings, import scripts.
- **Describe tab:** paste your narration or describe a scene in plain English and copy a ready-made prompt for any AI assistant; paste its reply back as your script. When Sketchreel runs inside Claude as an artifact, this tab writes the script for you directly.

## Recording a video

See [docs/RECORDING.md](docs/RECORDING.md) for the workflow used on the channel: present line by line, record screen + voice in one take, clean the audio, edit in DaVinci Resolve.

## Checking a script from the command line

`tools/validate.py` loads a script into the app headlessly. It reports problems, timing per scene, overlapping text, text near the board edge and text too small for a phone, then renders the final frame of every scene plus a contact sheet.

```bash
pip install playwright pillow && playwright install chromium
python3 tools/validate.py examples/02-p-vs-np-full.sketch --out frames/
python3 tools/validate.py my-video.sketch --time        # timing only
```

This is what the AI "film crew" workflow in the companion skills repo uses to check every build.

## Examples

| File | What it is |
| --- | --- |
| `examples/01-post-quantum-cryptography-full.sketch` | *Did AI Break Encryption? Post-Quantum Cryptography Explained*: full video, 23 scenes, ~17:40 |
| `examples/02-p-vs-np-full.sketch` | *Could AI Solve P vs NP?*: full video with Sudoku and the 91 padlock, ~10:30 |
| `examples/03-channel-ident-and-end-card.sketch` | Channel ident and end card |
| `examples/04`–`06` | Earlier and shorter P vs NP cuts |
| `examples/07-client-and-server.sketch` | A tiny networking explainer |
| `examples/08-which-sort-scales.sketch` | A chart-based example |

All examples are also built into the app's **Examples…** menu.

## How it works

Everything lives in `index.html`: plain HTML, CSS and JavaScript, no framework and no build. The parser turns each line into a command; the renderer draws SVG with rough.js and animates with the Web Animations API on a virtual clock, which is what makes pause, scrub, fast-forward and line-by-line presenting work. Projects are saved in `localStorage`.

## Contributing

Issues and pull requests are welcome. Good first contributions: new commands (add them to the `CAT` catalogue so they get docs and autocomplete for free), new example scripts, and browser fixes. Please run `tools/validate.py` on the examples before sending a change to the renderer.

## License

MIT. See [LICENSE](LICENSE).
