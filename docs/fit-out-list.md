*L.I.F.E. — Build A fit-out*

# What's left to buy

The strip is mounted, the supply is on the shelf and the controller has arrived. Nothing below has a lead time; shops and prices are [further down](#where-to-get-it-and-what-it-costs). The bench test needs part of it: see the bottom of this page.

- 3 already owned
- 22 to buy, plus 9 optional
- about € 215, without shipping
- 0 with a lead time

## In the workshop

- [x] LED strip, already mounted in aluminium profile — WS2813 · 5 V · 4 × 150 cm
- [x] Power supply, DIN rail with covered terminals — Mean Well HDR-60-5 · 6.5 A
- [x] LED controller — arrived — QuinLED Dig-Quad v3 · LAN

## Protection

*between the supply and everything else*

- [ ] **ATO blade fuses, 3 A (violet)** — `ATO / ATC standard · × 4`  
  One per side, in the ATO holders already on the board: according to QuinLED the v3 has five. Your four sides never draw more than 1.25 A each once the per-output limiter is set. Note: outputs 1 and 2 share a fuse, and so do 3 and 4. § 06 of the build manual shows how each side still gets its own.
- [ ] **ATO blade fuse, 7.5 A (brown)** — `ATO / ATC standard · × 1`  
  On the main DC feed, between the supply and the board. Sized to protect the 1.5 mm² cable, not the supply.
- [ ] **Inline fuse holder** — `for ATO blade · × 1`  
  For the 7.5 A in the main feed. The outputs need no separate holders, those are on the board. If you do not see five ATO holders on yours, buy four more.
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
- [ ] **Ratchet terminal crimper** — `for insulated terminals, red and blue · × 1`  
  For these push-on terminals and the ring tags of the earth. The ferrule crimper cannot do this. If it comes with an assortment, check that the push-on terminals are fully insulated.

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
- [ ] **GX12 2-pin connectors** — `for the injection · × 4 pr`  
  Also only if the sides come apart. A different size from the GX16, so you cannot mix them up.

## For the board

*with these you can start today: § 08, step 01*

- [ ] **Ethernet patch cable** — `Cat 5e or better · × 1`  
  You took the LAN version, which is the right call inside an aluminium frame — but it now needs a cable reaching wherever the frame stands.
- [ ] **USB cable for flashing** — `per board revision · × 1`  
  Check which connector your v3 board carries before you buy — the QuinLED docs list it per revision. Needed once, to put WLED on it.
- [ ] **Multimeter** — `with continuity beep · × 1`  
  Skip it if you own one. Steps 04, 07 and 10 of the build cannot be done without.

## Optional — handy to have

*not needed to make it work; not counted above*

- [ ] **Raspberry Pi 5 with supply and card** — `4 GB · 27 W · 32 GB · × 1`  
  Only for the app's live link and the scripts. WLED, the presets and the schedule work without it.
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

## Where to get it and what it costs

*prices including VAT, found through a search engine on 1 January 2027*

| Part | Where | Price |
|---|---|---|
| ATO fuses 3 A, pack of 10 | [Blauwe Stroom](https://www.blauwestroomshop.nl/steekzekering-ato.html) | € 4.00 |
| ATO fuses 7.5 A, pack of 10 | [Blauwe Stroom](https://www.blauwestroomshop.nl/steekzekering-ato.html) | € 4.00 |
| ATO fuse holder, × 1 | [AEP Eindhoven](https://www.aep-ehv.nl/categorie/170/ato-steekzekering.html) | € 3.24 |
| C14 inlet with fuse and two-pole switch | [Allekabels](https://www.allekabels.nl/stekker/1242/1064830/chassisdeel-c14.html) | € 6.29 |
| T1A slow-blow, pack of 10 | [Allekabels](https://www.allekabels.nl/zekering/7365/1067778/glaszekering.html) | € 2.29 |
| C13 mains lead, 2 m | [Kabeldirect](https://www.kabeldirect.nl/c13-schuko-voedingskabel-3-x-0-75mm2-2-meter-zwart.html) | € 5.95 |
| Mains wire 1.0 mm², 1 m brown + 1 m blue | [Sander Vunderink](https://www.sandervunderink.nl/draad-kabel/montagesnoer) | € 1.28 |
| Terminal crimper + terminals | [Amazon](https://www.amazon.nl/kabelschoenen-kabelschoentang-ratelfunctie-huishoudelijke-doe-het-zelf/dp/B0CP6WVFSZ) | € 20.99 |
| Cable 4 × 0.75 mm², 10 m | [Elektroschakelmateriaal](https://www.elektroschakelmateriaal.nl/products/lapp-tu3686219-olf-cl-110-4g0-75-mt-100461) | € 13.40 |
| Cable 2 × 0.75 mm², 10 m | [Elektroschakelmateriaal](https://www.elektroschakelmateriaal.nl/t/elektrotechniek/draad-kabel/vmvl-kabel/vmvl-per-meter) | € 5.40 |
| Cable 2 × 1.5 mm², 1 m | [Elektramat](https://www.elektramat.nl/vmvl-h05vv-f-kabel-2x1-5mm2-zwart-per-meter/) | € 1.25 |
| Ferrules + crimper | [bol](https://www.bol.com/nl/nl/p/krimptang-adereindhulstang-set-1200-hulzen-ratelhulpsysteem-klembereik-0-25-10-mm2-rheme/9300000146723715/) | € 19.99 |
| Earth wire 1.5 mm², 8 m | [Display Elektronica](https://display-elektronica.nl/Webwinkel-Product-303115549/Montagesnoer-1.5mm%C2%B2-Groen-Geel-Soepel-Per-meter.html) | € 5.60 |
| Solder, flux, heatshrink, strain reliefs | DIY store | ± € 15.00 |
| DIN enclosure IP65, 18 modules | [Vekto](https://www.vekto.nl/18-modules-ip65) | € 55.68 |
| M16 glands with nut, × 9 | [123GroepenKast](https://123groepenkast.nl/Standaard-Wartel-M16-Moer) | € 9.99 |
| Split gland, × 1 | electrical wholesaler | ± € 10.00 |
| Network cable | DIY store | ± € 5.00 |
| USB cable | DIY store | ± € 5.00 |
| Multimeter with continuity beep | [bol](https://www.bol.com/be/nl/l/multimeters-doorgangstest/28955/7560998494/) | € 18.95 |
| **Needed, together** | | **€ 213.30** |

Count on **about € 215, plus shipping**. Strike what you already own: the two crimpers and the multimeter are about € 60 together.

- **Check the price before you order.** The shop pages themselves could not be opened; some search results may be old. A ± is an estimate, no price was found for it.
- **Bundle.** These are the prices found per item, not the smartest order: for a few cents a metre, one more shop costs you more in shipping. First collect everything you can at one electrical shop.
- **The 4-core cable** has a green/yellow core. Leave it unused as the spare: green/yellow is for earth only. Write down which core is +, − and data, because they are not red, black and green.
- **The inlet** here is the version with the switch. Without it, one costs about € 4. For either, check that it has 6.3 mm tags. If it is a solder version, take another one; the push-on terminals do not fit it.
- **The enclosure:** check the inside size before you order. The supply is over 50 mm wide, and the Dig-Quad has to fit beside it.

Only if the sides come apart for transport:

| Part | Where | Price |
|---|---|---|
| GX16 4-pin, × 4 | [TinyTronics](https://www.tinytronics.nl/en/cables-and-connectors/connectors/aviation-style/gx16/gx16-4-connector-set) | € 8.00 |
| GX12 2-pin for the injection, × 4 | [TinyTronics](https://www.tinytronics.nl/en/cables-and-connectors/connectors/aviation-style/gx12/gx12-2-connector-set) | € 8.00 |
| **Connectors, together** | | **€ 16.00** |

Optional, where a price was found:

| Part | Where | Price |
|---|---|---|
| Raspberry Pi 5, 4 GB | [Kiwi Electronics](https://www.kiwi-electronics.com/en/raspberry-pi-5-4gb-11579) | € 127.04 |
| Official 27 W supply | [Kiwi Electronics](https://www.kiwi-electronics.com/en/raspberry-pi-27w-usb-c-power-supply-white-eu-11581) | € 12.09 |
| MicroSD 32 GB with Raspberry Pi OS | [Kiwi Electronics](https://www.kiwi-electronics.com/en/32gb-microsd-with-raspberry-pi-os-4269) | € 35.69 |
| GL.iNet Mango travel router | [Amazon](https://www.amazon.nl/GL-iNet-GL-MT300N-V2-Reiserouter-Repeater-Extender/dp/B073TSK26W) | € 30.99 |
| **Optional, together** | | **€ 205.81** |

> ## What the bench test needs
>
> Supply, board and the strip you already have, and from this list: the whole mains side, the inlet with its fuse, the enclosure, the earth wire, the 1.5 mm² cable with the 7.5 A fuse and its holder, the 3 A fuse for one output, both crimpers, ferrules, the USB and network cables and a multimeter. **Never put mains on a loose HDR with a bare cable end**: the inlet goes in the box and the box is closed first. The other three sides, the injection and the connectors can wait.
>
> Follow § 08 of the build manual, steps 01 to 08. Flash WLED, turn the brightness limiter **on** with the per-output limiter at `1250 mA` on each output and *mA/LED* on 60 — `5000 mA` together, which keeps the supply cool in its box with the ESP32 on the same rail — then light one side.
>
> That proves the electronics and settles the one number still open: count the LEDs in 10 cm and set pixels-per-segment to match. The listing claims both 90 LEDs/m and 100 pixels/m, and on WS2813 one LED is one pixel, so only one of them is true.

------------------------------------------------------------------------

[Build manual →](build-manual.md) · 540 px · 135 a side · 5 V · HDR-60-5 · 6.5 A · ABL 4 × 1250 mA · Frame 150 × 150 cm
