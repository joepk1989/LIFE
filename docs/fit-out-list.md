*L.I.F.E. — Build A fit-out*

# What's left to buy

The strip is mounted, the supply is on the shelf and the controller is on its way from China. Everything below is shelf stock at Conrad, TinyTronics or a local automotive shop — none of it has a lead time. The bench test needs part of it: see the bottom of this page.

- 3 already owned
- 20 to buy, plus 8 optional
- 0 with a lead time

## In the workshop

- [x] LED strip, already mounted in aluminium profile — WS2813 · 5 V · 4 × 150 cm
- [x] Power supply, DIN rail with covered terminals — Mean Well HDR-60-5 · 6.5 A
- [x] LED controller — ordered, ships from ALLNET China — QuinLED Dig-Quad v3 · LAN

## Protection

*between the supply and everything else*

- [ ] **ATO blade fuses, 3 A (violet)** — `ATO / ATC standard · × 4`  
  One per output. The Dig-Quad will pass up to 10 A a terminal; your four sides never draw more than 1.25 A each once the per-output limiter is set. **Look at the board first:** if your v3 has its own replaceable fuse per output, buy 3 A in that type instead.
- [ ] **ATO blade fuse, 7.5 A (brown)** — `ATO / ATC standard · × 1`  
  On the main DC feed, between the supply and the board. Sized to protect the 1.5 mm² cable, not the supply.
- [ ] **Inline fuse holders** — `for ATO blade · × 5`  
  Blade type, screw or bolt mount. Five in total — four outputs and the feed. Only one, for the feed, if the board fuses its own outputs: wait for the board before buying the other four.
- [ ] **IEC C14 inlet with fuse holder** — `panel mount · T1A · × 1`  
  Mains into the enclosure. A 32.5 W supply uses little, but it takes a short, high surge at switch-on, so the fuse has to be slow-blow. Check Mean Well's advice in the HDR-60 datasheet; a T1A that blows at the moment you plug in is that surge. Build B's LRS needs a bigger one.
- [ ] **T1A slow-blow fuses** — `glass, 5 × 20 mm · × 3`  
  The inlet is usually sold without one. Two spares.

## Mains side

*for the first metre, before the supply*

- [ ] **C13 mains lead, earthed plug** — `230 V · × 1`  
  From the wall to the inlet.
- [ ] **Mains wire, brown and blue** — `1.0 mm² · × 0.5 m each`  
  Inlet to supply, inside the box.
- [ ] **Insulated push-on terminals** — `for the inlet's tags, usually 6.3 mm · × 3`  
  Live, neutral and earth. Fully insulated, so nothing on the back of the inlet stays bare.

## Wire and terminations

*5 V is unforgiving over 1.5 m — buy the spare pair*

- [ ] **4-core cable, 0.75 mm²** — `0.75 mm² ≈ 18 AWG · × 10 m`  
  One run per side: V+, ground, data, and a spare core you will be glad of later. Counted for a box at one corner of the frame: about 6 m to reach the four input ends, plus slack and mistakes. A box on the floor needs more — decide where it sits first (build manual, § 16).
- [ ] **2-core cable, 0.75 mm² — injection** — `0.75 mm² ≈ 18 AWG · × 10 m`  
  At 5 V the far end of a 1.5 m run sags and the colour drifts warm. Feeding power to both ends of each side fixes it; this is the pair that does it. Same count as above, from the box to the four far ends.
- [ ] **2-core cable, 1.5 mm²** — `1.5 mm² ≈ 16 AWG · × 1 m`  
  Supply to board. Short run, high current — this is the one carrying all four sides at once.
- [ ] **Bootlace ferrules + crimper** — `0.75 & 1.5 mm² assortment · × 1`  
  The Dig-Quad and the HDR are both screw terminals. Bare stranded wire in a screw terminal works loose and heats up; ferrules are the difference between a prototype and an installation. Include twin ferrules, for the terminals that take the feed and the injection wire together.
- [ ] **Earth bonding wire, green/yellow** — `1.5 mm² + ring tags · × 8 m`  
  The aluminium profiles are exposed metal and mains is in the same box. Bond the profiles back to the inlet's earth: the HDR is class II and has no earth terminal, so the wire runs from the inlet straight to a ring tag on each of the four profiles. Linking four 150 cm sides takes about 4.5 m, plus the lead from the box.
- [ ] **Consumables**  
  Solder, flux, assorted heatshrink, strain reliefs. Soldering to WS2813 pads wants a fine tip and a fast hand — the pads lift easily.

## Enclosure

*the HDR is DIN rail, so build around that*

- [ ] **DIN rail enclosure + short rail** — `TS35 rail · × 1`  
  Closed box, big enough for the supply, the fuse holders and the Dig-Quad in its acrylic case. Mains and 5 V in one place, nothing exposed.
- [ ] **Cable glands** — `M12 / M16 · × 9, + 1 split`  
  Two per side — the 4-core cable and the injection pair — and one for the earth wire. The split one is for Ethernet: a moulded plug does not fit through an ordinary gland. The panel-mount inlet needs none. They take the strain instead of the terminal screws.
- [ ] **GX16 4-pin connectors** — `4-pin aviation, panel + lead · × 4 pr`  
  Only if the sides come apart for transport. Screw-locking and keyed, which is what you want when you are assembling at a venue in the dark. Four pins cover V+, ground, data and spare; the injection pair needs a connector of its own.

## For the board

*have these ready for the day it lands*

- [ ] **Ethernet patch cable** — `Cat 5e or better · × 1`  
  You took the LAN version, which is the right call inside an aluminium frame — but it now needs a cable reaching wherever the frame stands.
- [ ] **USB cable for flashing** — `per board revision · × 1`  
  Check which connector your v3 board carries before you buy — the QuinLED docs list it per revision. Needed once, to put WLED on it.
- [ ] **Multimeter** — `with continuity beep · × 1`  
  Skip it if you own one. Steps 04, 07 and 10 of the build cannot be done without.

## Optional — handy to have

*not needed to make it work; not counted above*

- [ ] **Feet or a wall fixing** — `depends on the frame · × 1 set`  
  People step into this frame and lean on it. Decide this first (build manual, § 16): it also settles where the box sits and how much cable you need.
- [ ] **IEC C14 inlet with fuse *and* two-pole switch** — `instead of the plain inlet · × 1`  
  Switches live and neutral together, so it does not matter which way round the plug sits. Choose before you buy the plain one, the cut-out differs. Working in the box still means: plug out.
- [ ] **Small travel router** — `with a LAN port · × 1`  
  The controller hangs on a network cable. At a venue without a router this is what lets your phone reach it.
- [ ] **Milky diffuser covers for the profiles** — `to fit your profile · × 4 × 150 cm`  
  At 90 LEDs a metre you see separate dots up close and in photos. Check first whether your profiles already have one.
- [ ] **Push button** — `momentary, normally open · × 1`  
  Next look, or on and off, without a phone. It needs a free input: see the v3 pinout, then set its GPIO under *Config → LED & Hardware*.
- [ ] **Thermometer for the box** — `standalone, with a probe on a lead · × 1`  
  For the first evenings it runs unattended. The standard WLED build does not read a temperature sensor.
- [ ] **Spares and labels** — `fuses, connectors, cable labels · × 1 set`  
  Two of every fuse, and a label at both ends of every cable.
- [ ] **Cable ramp or mat** — `as long as the walkway · × 1`  
  Wherever people cross the mains lead.

> ## What the bench test needs
>
> Supply, board and the strip you already have, and from this list: the whole mains side, the inlet with its fuse, the enclosure, the earth wire, the 1.5 mm² cable with the 7.5 A fuse and its holder, the 3 A fuse for one output, ferrules, the USB and network cables and a multimeter. **Never put mains on a loose HDR with a bare cable end**: the inlet goes in the box and the box is closed first. The other three sides, the injection and the connectors can wait.
>
> Follow § 08 of the build manual, steps 01 to 08. Flash WLED, turn the brightness limiter **on** with the per-output limiter at `1250 mA` on each output and *mA/LED* on 60 — `5000 mA` together, which keeps the supply cool in its box with the ESP32 on the same rail — then light one side.
>
> That proves the electronics and settles the one number still open: count the LEDs in 10 cm and set pixels-per-segment to match. The listing claims both 90 LEDs/m and 100 pixels/m, and on WS2813 one LED is one pixel, so only one of them is true.

------------------------------------------------------------------------

[Build manual →](build-manual.md) · 540 px · 135 a side · 5 V · HDR-60-5 · 6.5 A · ABL 4 × 1250 mA · Frame 150 × 150 cm
