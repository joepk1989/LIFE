*L.I.F.E. — Build A afbouw*

# Wat er nog gekocht moet worden

De strip zit in het profiel, de voeding ligt op de plank en de controller is binnen. Niets hieronder heeft levertijd; winkels en prijzen staan [verderop](#waar-je-het-haalt-en-wat-het-kost). Voor de test op de werkbank heb je een deel ervan nodig: zie onderaan deze pagina.

- 3 al in bezit
- 22 te kopen, plus 9 optioneel
- ongeveer € 215, zonder verzendkosten
- 0 met levertijd

## In de werkplaats

- [x] LED-strip, al gemonteerd in aluminium profiel — WS2813 · 5 V · 4 × 150 cm
- [x] Voeding, DIN-rail met afgedekte klemmen — Mean Well HDR-60-5 · 6,5 A
- [x] LED-controller — binnen — QuinLED Dig-Quad v3 · LAN

## Beveiliging

*tussen de voeding en al het andere*

- [ ] **ATO-steekzekeringen, 3 A (violet)** — `ATO / ATC standaard · × 4`  
  Eén per zijde, in de ATO-houders die al op de print zitten: volgens QuinLED heeft de v3 er vijf. Jouw vier zijden trekken elk nooit meer dan 1,25 A zodra de begrenzer per uitgang ingesteld is. Let op: uitgang 1 en 2 delen een zekering, en 3 en 4 ook. In § 06 van de bouwhandleiding staat hoe elke zijde toch een eigen krijgt.
- [ ] **ATO-steekzekering, 7,5 A (bruin)** — `ATO / ATC standaard · × 1`  
  Op de hoofd-DC-toevoer, tussen de voeding en de controller. Gekozen om de 1,5 mm² kabel te beschermen, niet de voeding.
- [ ] **Zekeringhouder, inline** — `voor ATO-steekzekering · × 1`  
  Voor de 7,5 A in de hoofdtoevoer. Voor de uitgangen zijn geen losse houders nodig, die zitten op de print. Zie je op jouw print geen vijf ATO-houders, koop er dan vier bij.
- [ ] **IEC C14 apparaatingang met zekeringhouder** — `paneelmontage · T1A · × 1`  
  Netspanning de behuizing in. Een voeding van 32,5 W verbruikt weinig, maar trekt bij het inschakelen heel even een hoge piek, dus de zekering moet traag zijn. Controleer het advies van Mean Well in het datablad van de HDR-60; een T1A die doorbrandt op het moment dat je de stekker insteekt, is die piek. De LRS van Build B heeft een zwaardere nodig.
- [ ] **Zekeringen T1A, traag** — `glas, 5 × 20 mm · × 3`  
  De inlaat wordt meestal zonder zekering verkocht. Twee reserve.

## Netkant

*voor de eerste meter, vóór de voeding*

- [ ] **C13-netsnoer met geaarde stekker** — `230 V · × 1`  
  Van het stopcontact naar de inlaat.
- [ ] **Netdraad, bruin en blauw** — `1,0 mm² · × 0,5 m elk`  
  Van de inlaat naar de voeding, binnen de kast.
- [ ] **Geïsoleerde vlakstekkers** — `voor de lippen van de inlaat, meestal 6,3 mm · × 3`  
  Fase, nul en aarde. Volledig geïsoleerd, zodat er achter op de inlaat niets bloot blijft.
- [ ] **Kabelschoentang met ratel** — `voor geïsoleerde kabelschoenen, rood en blauw · × 1`  
  Voor deze vlakstekkers en de ringkabelschoenen van de aarde. De tang voor adereindhulzen kan dit niet. Zit er een assortiment bij, kijk dan of de vlakstekkers volledig geïsoleerd zijn.

## Bedrading en aansluitingen

*5 V is meedogenloos over 1,5 m — koop het extra paar*

- [ ] **4-aderige kabel, 0,75 mm²** — `0,75 mm² ≈ 18 AWG · × 10 m`  
  Eén streng per zijde: V+, massa, data en een reserveader waar je later blij mee bent. Gerekend voor een kast op één hoek van het frame: zo'n 6 m tot de vier ingangskanten, plus speling en vergissingen. Een kast op de vloer vraagt meer — beslis eerst waar hij komt (bouwhandleiding, § 16).
- [ ] **2-aderige kabel, 0,75 mm² — bijvoeden** — `0,75 mm² ≈ 18 AWG · × 10 m`  
  Bij 5 V zakt het uiteinde van een streng van 1,5 m weg en verkleurt het licht naar warm. Elke zijde aan beide kanten voeden lost dat op; dit is het paar dat dat doet. Zelfde telling als hierboven, van de kast naar de vier verre uiteinden.
- [ ] **2-aderige kabel, 1,5 mm²** — `1,5 mm² ≈ 16 AWG · × 1 m`  
  Van voeding naar controller. Korte afstand, hoge stroom — deze draagt alle vier de zijden tegelijk.
- [ ] **Adereindhulzen + krimptang** — `assortiment 0,75 & 1,5 mm² · × 1`  
  De Dig-Quad en de HDR hebben allebei schroefklemmen. Kale soepele draad in een schroefklem werkt los en wordt warm; adereindhulzen zijn het verschil tussen een prototype en een installatie. Neem er ook dubbele bij, voor de klemmen waar toevoer en bijvoeding samen in gaan.
- [ ] **Aardleiding, geel/groen** — `1,5 mm² + ringkabelschoenen · × 8 m`  
  De aluminium profielen zijn onbeschermd metaal en de netspanning zit in dezelfde kast. Verbind de profielen met de aarde van de apparaatingang: de HDR is klasse II en heeft geen aardklem, dus de draad loopt van de ingang rechtstreeks naar een ringkabelschoen op elk van de vier profielen. Vier zijden van 150 cm doorlussen kost zo'n 4,5 m, plus de draad vanaf de kast.
- [ ] **Verbruiksmateriaal**  
  Soldeer, vloeimiddel, krimpkous in maten, trekontlastingen. Solderen aan WS2813-pads vraagt een fijne punt en een snelle hand — de pads laten makkelijk los.

## Behuizing

*de HDR is DIN-rail, dus bouw daaromheen*

- [ ] **DIN-rail kast + kort stuk rail** — `TS35-rail · × 1`  
  Gesloten kast, groot genoeg voor de voeding, de zekeringhouders en de Dig-Quad in zijn acrylbehuizing. Netspanning en 5 V op één plek, niets open en bloot.
- [ ] **Wartels** — `M12 / M16 · × 9, + 1 deelbare`  
  Twee per zijde — de 4-aderige kabel en het bijvoedingspaar — en één voor de aarddraad. De deelbare is voor ethernet: een aangegoten stekker past niet door een gewone wartel. De paneelinlaat heeft er geen nodig. Zij nemen de trek op in plaats van de klemschroeven.
- [ ] **GX16 4-polige connectoren** — `4-polig aviation, paneel + kabeldeel · × 4 pr`  
  Alleen als de zijden los moeten voor transport. Schroefvergrendeld en gecodeerd, precies wat je wilt als je in het donker op locatie staat op te bouwen. Vier polen zijn genoeg voor V+, massa, data en reserve; het bijvoedingspaar heeft een eigen connector nodig.
- [ ] **GX12 2-polige connectoren** — `voor het bijvoeden · × 4 pr`  
  Ook alleen als de zijden los moeten. Een ander formaat dan de GX16, zodat je ze niet kunt verwisselen.

## Voor de controller

*hiermee kun je vandaag beginnen: § 08, stap 01*

- [ ] **Ethernet-patchkabel** — `Cat 5e of beter · × 1`  
  Je hebt de LAN-versie genomen, de juiste keuze binnen een aluminium frame — maar er moet nu wel een kabel liggen tot waar het frame staat.
- [ ] **USB-kabel om te flashen** — `per boardrevisie · × 1`  
  Kijk eerst welke connector jouw v3-board heeft — de QuinLED-documentatie vermeldt dat per revisie. Eén keer nodig, om WLED erop te zetten.
- [ ] **Multimeter** — `met doorgangspieper · × 1`  
  Sla over als je er een hebt. De stappen 04, 07 en 10 van de bouw kunnen niet zonder.

## Optioneel — handig om te hebben

*niet nodig om hem te laten werken; hierboven niet meegeteld*

- [ ] **Raspberry Pi 5 met voeding en kaart** — `4 GB · 27 W · 32 GB · × 1`  
  Alleen voor de live-koppeling van de app en de scripts. WLED, de presets en het tijdschema werken zonder.
- [ ] **Voeten of een wandbevestiging** — `hangt van het frame af · × 1 set`  
  Mensen stappen in dit frame en leunen ertegen. Beslis dit eerst (bouwhandleiding, § 16): het bepaalt ook waar de kast komt en hoeveel kabel je nodig hebt.
- [ ] **IEC C14-inlaat met zekering *én* tweepolige schakelaar** — `in plaats van de gewone inlaat · × 1`  
  Schakelt fase en nul tegelijk, dus het maakt niet uit hoe de stekker zit. Kies voordat je de gewone koopt, het gat in de kast is anders. Voor werk in de kast blijft gelden: stekker eruit.
- [ ] **Kleine reisrouter** — `met LAN-poort · × 1`  
  De controller hangt aan een netwerkkabel. Op een locatie zonder router kan je telefoon hem hiermee bereiken.
- [ ] **Melkwitte afdekking voor de profielen** — `passend op je profiel · × 4 × 150 cm`  
  Bij 90 LED's per meter zie je van dichtbij en op foto's losse puntjes. Kijk eerst of je profielen er al een hebben.
- [ ] **Drukknop** — `maakcontact · × 1`  
  Volgende look, of aan en uit, zonder telefoon. Hij heeft een vrije ingang nodig: zie de v3-pinout, en stel dan zijn GPIO in onder *Config → LED & Hardware*.
- [ ] **Thermometer voor de kast** — `los, met een voeler aan een draad · × 1`  
  Voor de eerste avonden dat hij onbeheerd aanstaat. De standaardversie van WLED leest geen temperatuursensor uit.
- [ ] **Reserve en labels** — `zekeringen, connectoren, kabellabels · × 1 set`  
  Twee van elke zekering, en een label aan beide einden van elke kabel.
- [ ] **Kabelbrug of mat** — `zo lang als het looppad · × 1`  
  Overal waar mensen over het netsnoer lopen.

## Waar je het haalt en wat het kost

*prijzen inclusief btw, gevonden via een zoekmachine op 1 januari 2027*

| Onderdeel | Waar | Prijs |
|---|---|---|
| ATO-zekeringen 3 A, 10 stuks | [Blauwe Stroom](https://www.blauwestroomshop.nl/steekzekering-ato.html) | € 4,00 |
| ATO-zekeringen 7,5 A, 10 stuks | [Blauwe Stroom](https://www.blauwestroomshop.nl/steekzekering-ato.html) | € 4,00 |
| Zekeringhouder ATO, × 1 | [AEP Eindhoven](https://www.aep-ehv.nl/categorie/170/ato-steekzekering.html) | € 3,24 |
| C14-inlaat met zekering en tweepolige schakelaar | [Allekabels](https://www.allekabels.nl/stekker/1242/1064830/chassisdeel-c14.html) | € 6,29 |
| T1A traag, 10 stuks | [Allekabels](https://www.allekabels.nl/zekering/7365/1067778/glaszekering.html) | € 2,29 |
| C13-netsnoer, 2 m | [Kabeldirect](https://www.kabeldirect.nl/c13-schuko-voedingskabel-3-x-0-75mm2-2-meter-zwart.html) | € 5,95 |
| Netdraad 1,0 mm², 1 m bruin + 1 m blauw | [Sander Vunderink](https://www.sandervunderink.nl/draad-kabel/montagesnoer) | € 1,28 |
| Kabelschoentang + kabelschoenen | [Amazon](https://www.amazon.nl/kabelschoenen-kabelschoentang-ratelfunctie-huishoudelijke-doe-het-zelf/dp/B0CP6WVFSZ) | € 20,99 |
| Kabel 4 × 0,75 mm², 10 m | [Elektroschakelmateriaal](https://www.elektroschakelmateriaal.nl/products/lapp-tu3686219-olf-cl-110-4g0-75-mt-100461) | € 13,40 |
| Kabel 2 × 0,75 mm², 10 m | [Elektroschakelmateriaal](https://www.elektroschakelmateriaal.nl/t/elektrotechniek/draad-kabel/vmvl-kabel/vmvl-per-meter) | € 5,40 |
| Kabel 2 × 1,5 mm², 1 m | [Elektramat](https://www.elektramat.nl/vmvl-h05vv-f-kabel-2x1-5mm2-zwart-per-meter/) | € 1,25 |
| Adereindhulzen + tang | [bol](https://www.bol.com/nl/nl/p/krimptang-adereindhulstang-set-1200-hulzen-ratelhulpsysteem-klembereik-0-25-10-mm2-rheme/9300000146723715/) | € 19,99 |
| Aarddraad 1,5 mm², 8 m | [Display Elektronica](https://display-elektronica.nl/Webwinkel-Product-303115549/Montagesnoer-1.5mm%C2%B2-Groen-Geel-Soepel-Per-meter.html) | € 5,60 |
| Soldeer, flux, krimpkous, trekontlasting | bouwmarkt | ± € 15,00 |
| DIN-kast IP65, 18 modules | [Vekto](https://www.vekto.nl/18-modules-ip65) | € 55,68 |
| Wartels M16 met moer, × 9 | [123GroepenKast](https://123groepenkast.nl/Standaard-Wartel-M16-Moer) | € 9,99 |
| Deelbare wartel, × 1 | elektragroothandel | ± € 10,00 |
| Netwerkkabel | bouwmarkt | ± € 5,00 |
| USB-kabel | bouwmarkt | ± € 5,00 |
| Multimeter met doorgangspieper | [bol](https://www.bol.com/be/nl/l/multimeters-doorgangstest/28955/7560998494/) | € 18,95 |
| **Nodig, samen** | | **€ 213,30** |

Reken op **ongeveer € 215, plus verzendkosten**. Streep weg wat je al hebt: de twee tangen en de multimeter zijn samen zo'n € 60.

- **Kijk de prijs na voordat je bestelt.** De winkelpagina's zelf waren niet te openen; sommige zoekresultaten kunnen oud zijn. Een ± is een schatting, daar is geen prijs voor gevonden.
- **Bundel.** Dit zijn de gevonden prijzen per stuk, niet de slimste bestelling: bij een dubbeltje verschil per meter kost een extra winkel je meer aan verzending. Zoek eerst alles wat kan bij één elektrawinkel bij elkaar.
- **De 4-aderige kabel** heeft een geel/groene ader. Die blijft ongebruikt als reserve: geel/groen is alleen voor aarde. Noteer welke ader +, − en data is, want ze zijn niet rood, zwart en groen.
- **De inlaat** is hier de versie met schakelaar. Zonder schakelaar kost hij ongeveer € 4. Controleer bij allebei of hij lippen van 6,3 mm heeft. Is het een soldeerversie, neem dan een andere; de kabelschoenen passen er niet op.
- **De kast:** controleer de binnenmaat voordat je bestelt. De voeding is ruim 50 mm breed, en ernaast moet de Dig-Quad passen.

Alleen als de zijden los moeten voor transport:

| Onderdeel | Waar | Prijs |
|---|---|---|
| GX16 4-polig, × 4 | [TinyTronics](https://www.tinytronics.nl/en/cables-and-connectors/connectors/aviation-style/gx16/gx16-4-connector-set) | € 8,00 |
| GX12 2-polig voor het bijvoeden, × 4 | [TinyTronics](https://www.tinytronics.nl/en/cables-and-connectors/connectors/aviation-style/gx12/gx12-2-connector-set) | € 8,00 |
| **Connectoren, samen** | | **€ 16,00** |

Optioneel, waarvoor een prijs is gevonden:

| Onderdeel | Waar | Prijs |
|---|---|---|
| Raspberry Pi 5, 4 GB | [Kiwi Electronics](https://www.kiwi-electronics.com/en/raspberry-pi-5-4gb-11579) | € 127,04 |
| Officiële 27 W-voeding | [Kiwi Electronics](https://www.kiwi-electronics.com/en/raspberry-pi-27w-usb-c-power-supply-white-eu-11581) | € 12,09 |
| MicroSD 32 GB met Raspberry Pi OS | [Kiwi Electronics](https://www.kiwi-electronics.com/en/32gb-microsd-with-raspberry-pi-os-4269) | € 35,69 |
| Reisrouter GL.iNet Mango | [Amazon](https://www.amazon.nl/GL-iNet-GL-MT300N-V2-Reiserouter-Repeater-Extender/dp/B073TSK26W) | € 30,99 |
| **Optioneel, samen** | | **€ 205,81** |

> ## Wat de test op de werkbank nodig heeft
>
> Voeding, controller en de strip die je al hebt, en van deze lijst: de hele netkant, de apparaatingang met zijn zekering, de kast, de aarddraad, de 1,5 mm²-kabel met de zekering van 7,5 A en zijn houder, de zekering van 3 A voor één uitgang, beide tangen, adereindhulzen, de USB- en de netwerkkabel en een multimeter. **Zet nooit netspanning op een losse HDR met een kaal kabeleind**: de inlaat gaat in de kast en eerst gaat de kast dicht. De andere drie zijden, het bijvoeden en de connectoren kunnen wachten.
>
> Volg § 08 van de bouwhandleiding, stap 01 tot en met 08. Flash WLED, zet de helderheidsbegrenzer **aan** met de begrenzer per uitgang op `1250 mA` per uitgang en *mA/LED* op 60 — samen `5000 mA`, zodat de voeding koel blijft in zijn kast met de ESP32 op dezelfde voeding — en laat één zijde branden.
>
> Dat bewijst de elektronica en beslecht het enige getal dat nog openstaat: tel de LED's in 10 cm en zet het aantal pixels per segment daarop. De advertentie claimt zowel 90 LED's/m als 100 pixels/m, en bij WS2813 is één LED één pixel — dus maar één van de twee kan kloppen.

------------------------------------------------------------------------

[Bouwhandleiding →](build-manual.nl.md) · 540 px · 135 per zijde · 5 V · HDR-60-5 · 6,5 A · ABL 4 × 1250 mA · Frame 150 × 150 cm
