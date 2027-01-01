# Pi scripts

Five Python files that talk to the frame's WLED controller over the network. Standard library only, Python 3.8 or newer: nothing to install on a fresh Raspberry Pi OS. They also run on any laptop on the same network.

> **Not yet tested on the hardware.** These scripts were written from the description in the [build manual](../docs/build-manual.md) (§ 10) and the controller app, and checked against a stand-in that imitates WLED's JSON API and DDP receiver — not against the real Dig-Quad. Expect to fix small things the first time they meet the frame.

| File | What it does |
| --- | --- |
| `wled.py` | Client for the WLED JSON API: read info and state, apply state, look effects up by name. Also `send_ddp()` for streaming pixels, and the note on why animation should use DDP instead of HTTP. |
| `frame.py` | The frame as four named sides (top, right, bottom, left), with the controller app's moods and a hue sweep. Also a command-line tool. **`PIXELS_PER_SIDE = 135`** at the top is the one number everything depends on: 135 for Build A, 21 for Build B. |
| `test_link.py` | Four checks — hostname resolves, WLED answers, pixel count matches `PIXELS_PER_SIDE`, the four side segments exist — then lights each side in turn so you can confirm by eye. Takes the pixel count from `frame.py`. |
| `presets.py` | Writes ten fixed looks into WLED as presets, sets the one that comes up at power-up, and sets a daily on and off time. See below. |
| `bridge.py` | Serves the controller app (`../controller/`) over plain http and gives it a live link to the frame. See below. |
| `install-service.sh` | Makes `bridge.py` start by itself with the Pi. See below. |

## Usage

```bash
# after wiring: write the four-side segment layout into the controller
python3 frame.py --host life-frame.local --setup
```

```bash
# prove the link (the Phase 1 finish line)
python3 test_link.py --host life-frame.local
```

```bash
# drive it
python3 frame.py --mood golden --bri 70
python3 frame.py --sweep 8
python3 frame.py --off
```

`--setup` changes what the controller is doing now; it does not survive a power cut by itself. Tick **Make a segment for each output** in WLED's LED settings ([build manual](../docs/build-manual.md), § 08, step 06) and WLED makes the same four sides every time it starts.

The scripts and the controller page count clockwise seen from the front: top from left to right, right from top to bottom, bottom from right to left, left from bottom to top. A side that runs the other way is corrected in WLED, with **Reversed** on that output.

Moods: `prism`, `afterglow`, `golden`, `bloom`, `forest`, `current` — the same colour stops as the app.

## Presets and a daily schedule

```bash
python3 presets.py --host life-frame.local --write
```

Writes presets 1 to 10: the six moods as still light, a warm white for portraits, two slow moving looks, and *off*. `--list` shows them without changing anything. Preset 1 (Golden) also becomes the one that comes up after a power cut. The looks pass over the frame while they are saved. They live in the controller, so the WLED app can use them too. A number that already holds a preset of your own is not overwritten unless you add `--force`. Run `frame.py --setup` first.

```bash
python3 presets.py --host life-frame.local --schedule 17:00-23:00
```

On at 17:00 with preset 1 (`--preset 8` for another look), off at 23:00, every day, Dutch time including summer time. `--no-schedule` removes it. The controller does this itself; the Pi does not have to be on. Three things to know:

- **WLED needs to know the time.** It gets it from the internet, from its next start onwards. Without internet it only knows the time `bridge.py` tells it, every ten minutes — and then the Pi's own clock has to be right, which without internet takes a clock battery (the Pi 5 has a connector for one).
- **It acts at the minute itself.** Power that comes back at 03:00 brings up preset 1, and it stays on until the next off time.
- A timer you made by hand that calls one of these ten presets is replaced; other timers stay.

## Starting by itself

On the Pi, as your normal user:

```bash
./install-service.sh --host life-frame.local
```

From then on the bridge starts with the Pi and restarts if it stops. Anything after the script name is passed to `bridge.py`, so for a public place add `--public`. `--print` shows the service file without installing it, `--remove` takes it out again. If you move this folder, run it again.

## The bridge

The controller app on GitHub Pages, or opened from disk, cannot reach a `http://` device on your network: the browser blocks it. Run the bridge on a machine on the same network as the frame:

```bash
python3 bridge.py --host life-frame.local
```

Then open `http://<that machine>:8080/` in a browser. The page notices the bridge and its Device pane (menu → Device) gets a **Live** card:

- **Drive the frame** sends every change you make as a WLED state — the nearest WLED effect to what the page shows. It never touches the segment layout.
- **Stream every pixel** sends the page's own pixels, 30 times a second, over DDP. The frame then shows the page pixel for pixel; the brightness slider still works through WLED's own master brightness. When you stop, WLED goes back to its own effects after about 2.5 seconds.
- **Write the four segments** does what `frame.py --setup` does, using the pixel count set in the page's Frame pane.

If the page and the controller disagree on the number of pixels — the page starts on Build B's 84, Build A has 540 — streaming and writing segments are blocked, and a button sets the page to the controller's count.

The microphone (React mode) only works in a browser on the bridge machine itself, at `http://localhost:8080`: browsers do not open a microphone on a page that came over plain http from another machine.

The bridge answers these, and serves everything else from `../controller/`:

| Request | What happens |
| --- | --- |
| `GET /api/hello` | `{"bridge": true, "wled": host, "offline": bool, "public": bool}` |
| `GET /api/info` | the controller's `/json/info`, passed through |
| `POST /api/state` | the JSON body, passed to `/json/state` — only `on`, `bri`, `transition` and `seg` |
| `POST /api/pixels` | raw RGB bytes, 3 per pixel, sent to the frame over DDP (UDP port 4048) |

**`--public`** switches public mode on in every page the bridge serves and locks it: the page keeps Flash under 3 flashes a second and calms Comet, Sparkle and React, and the bridge holds WLED's own strobe to the same limit. It does not cover the WLED app, which can still start any effect.

Options: `--port` (default 8080) and `--bind` (default every interface; use `127.0.0.1` to keep it to this machine). The bridge has no password, so anyone on your network can open the page and use it: run it on your own network only. It does refuse requests that come from other websites, and requests that reach it under a public name.
