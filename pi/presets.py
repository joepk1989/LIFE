"""Write a fixed set of looks into WLED, and switch the frame on and off by the clock.

    python3 presets.py --host life-frame.local --list            # what would be written
    python3 presets.py --host life-frame.local --write           # presets 1-10, 1 at power-up
    python3 presets.py --host life-frame.local --schedule 17:00-23:00
    python3 presets.py --host life-frame.local --no-schedule

The presets live in the controller, so they work from the WLED app and a wall
button too, and keep working when the Pi is off. None of them flashes.

--write shows each look on the frame for a moment while WLED saves it, then puts
back what was there. A preset number that already holds something else is left
alone unless you add --force. Standard library only.
"""

import argparse
import re
import sys
import time

from frame import DEFAULT_HOST, MOODS, hex_to_rgb, light, sample
from wled import WLED, WLEDError

BOOT_PRESET = 1
OFF_PRESET = 10
TZ_EUROPE_CENTRAL = 2            # WLED's own number for CET/CEST


def _still(name):
    """Each side its own colour from the mood, as frame.py --mood does."""
    return [{"id": i, "fx": 0, "pal": 0, "col": [sample(MOODS[name], (i + 0.5) / 4)]} for i in range(4)]


def _moving(name, fx, speed, size=128):
    """A slow effect in the mood's own colours (palette 4 = our three colours)."""
    cols = [hex_to_rgb(h) for h in MOODS[name][:3]]
    return [{"id": i, "fx": fx, "sx": speed, "ix": size, "pal": 4, "col": cols} for i in range(4)]


def _white(rgb):
    return [{"id": i, "fx": 0, "pal": 0, "col": [rgb]} for i in range(4)]


# number: (name, brightness in %, segments)
PRESETS = {
    1: ("LIFE Golden", 70, _still("golden")),
    2: ("LIFE Afterglow", 70, _still("afterglow")),
    3: ("LIFE Bloom", 70, _still("bloom")),
    4: ("LIFE Forest", 70, _still("forest")),
    5: ("LIFE Current", 70, _still("current")),
    6: ("LIFE Prism", 70, _still("prism")),
    7: ("LIFE Portrait", 90, _white([255, 241, 218])),
    8: ("LIFE Slow drift", 60, _moving("bloom", 9, 20)),       # 9 = Rainbow, with our palette
    9: ("LIFE Breathe", 60, _moving("golden", 2, 20)),         # 2 = Breathe
    OFF_PRESET: ("LIFE Off", 0, None),
}


def preset_state(number):
    """The WLED request that applies a look and saves it as a preset."""
    name, bri, segs = PRESETS[number]
    state = dict(light(bri), transition=0, psave=number, n=name, ib=True, sb=False)
    if segs:
        state["seg"] = segs
    if number == BOOT_PRESET:
        state["bootps"] = BOOT_PRESET        # "Apply preset 1 at boot"
    return state


def stored(w):
    """The presets in the controller, {number: name}."""
    return {int(k): (v or {}).get("n") for k, v in w.presets().items() if k.isdigit() and int(k) and v}


def write(w, force=False, wait=10.0):
    # A preset only stores the sides that exist, so check before writing ten of them.
    before = w.state()
    if len(before.get("seg", [])) != 4:
        raise WLEDError("expected four segments, found %d. Run frame.py --setup first"
                        % len(before.get("seg", [])))
    taken = {k: n for k, n in stored(w).items() if k in PRESETS and n != PRESETS[k][0]}
    if taken and not force:
        raise WLEDError("already in use: %s. Add --force to overwrite"
                        % ", ".join("%d (%s)" % (k, n) for k, n in sorted(taken.items())))
    try:
        for number in PRESETS:
            name = PRESETS[number][0]
            w.set_state(preset_state(number))
            # WLED saves a moment later, from its main loop, one preset at a time.
            time.sleep(0.6)
            end = time.monotonic() + wait
            while stored(w).get(number) != name:
                if time.monotonic() > end:
                    raise WLEDError("preset %d was not saved" % number)
                time.sleep(0.5)
            print("%2d  %s" % (number, name))
    finally:
        w.set_state({k: before[k] for k in ("on", "bri", "transition", "seg") if k in before})


def parse_span(text):
    m = re.fullmatch(r"(\d{1,2}):(\d{2})-(\d{1,2}):(\d{2})", text)
    t = [int(x) for x in m.groups()] if m else [99] * 4
    if t[0] > 23 or t[2] > 23 or t[1] > 59 or t[3] > 59 or t[:2] == t[2:]:
        raise argparse.ArgumentTypeError("expected two different times, like 17:00-23:00")
    return t


def _is_ours(timer, presets):
    # Any timer that calls one of our presets counts as ours, also one added by hand.
    return timer.get("macro") in PRESETS and presets.get(timer.get("macro")) == PRESETS[timer["macro"]][0]


def schedule(w, span=None, preset=BOOT_PRESET):
    """Replace our on/off timers; timers that call other presets stay as they are."""
    have = stored(w)
    timers = [t for t in w.config().get("timers", {}).get("ins", []) if not _is_ours(t, have)]
    cfg = {"timers": {"ins": timers}}
    if span:
        missing = [k for k in (preset, OFF_PRESET) if k not in have]
        if missing:
            raise WLEDError("preset %s is not in the controller. Run --write first"
                            % ", ".join(map(str, missing)))
        for hour, minute, macro in ((span[0], span[1], preset), (span[2], span[3], OFF_PRESET)):
            timers.append({"en": 1, "hour": hour, "min": minute, "macro": macro, "dow": 127})
        cfg["if"] = {"ntp": {"en": True, "tz": TZ_EUROPE_CENTRAL}}
    w.set_config(cfg)
    if span:
        w.set_time()


def main(argv=None):
    p = argparse.ArgumentParser(description="Fixed presets and an on/off schedule for the L.I.F.E. frame.")
    p.add_argument("--host", default=DEFAULT_HOST, help="controller hostname or IP (default %(default)s)")
    p.add_argument("--list", action="store_true", help="show the presets; changes nothing")
    p.add_argument("--write", action="store_true", help="write the presets into the controller")
    p.add_argument("--force", action="store_true", help="overwrite other presets on these numbers")
    p.add_argument("--schedule", type=parse_span, metavar="ON-OFF", help="every day, e.g. 17:00-23:00")
    p.add_argument("--preset", type=int, default=BOOT_PRESET, choices=[k for k in PRESETS if k != OFF_PRESET],
                   help="the look the schedule switches on (default %(default)s)")
    p.add_argument("--no-schedule", action="store_true", help="remove the on/off times again")
    a = p.parse_args(argv)
    if a.schedule and a.no_schedule:
        p.error("choose --schedule or --no-schedule")
    if not (a.list or a.write or a.schedule or a.no_schedule):
        p.print_help()
        return 0

    if a.list:
        for number, (name, bri, _) in PRESETS.items():
            print("%2d  %-16s %3d %%%s" % (number, name, bri, "  at power-up" if number == BOOT_PRESET else ""))
    w = WLED(a.host)
    try:
        if a.write:
            write(w, a.force)
            print("saved. Preset %d comes up after a power cut." % BOOT_PRESET)
        if a.schedule:
            schedule(w, a.schedule, a.preset)
            print("on at %02d:%02d with preset %d, off at %02d:%02d, every day"
                  % (a.schedule[0], a.schedule[1], a.preset, a.schedule[2], a.schedule[3]))
        if a.no_schedule:
            schedule(w)
            print("schedule removed")
    except WLEDError as e:
        print("error: %s" % e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
