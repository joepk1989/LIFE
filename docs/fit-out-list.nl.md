*L.I.F.E. — Build A afbouw*

# Wat er nog gekocht moet worden

De strip zit in het profiel, de voeding ligt op de plank en de controller is onderweg uit China. Alles hieronder is voorraad bij Conrad, TinyTronics of een lokale auto-onderdelenzaak — niets ervan heeft levertijd. Voor de test op de werkbank heb je een deel ervan nodig: zie onderaan deze pagina.

- 3 al in bezit
- 20 te kopen, plus 8 optioneel
- 0 met levertijd

## In de werkplaats

- [x] LED-strip, al gemonteerd in aluminium profiel — WS2813 · 5 V · 4 × 150 cm
- [x] Voeding, DIN-rail met afgedekte klemmen — Mean Well HDR-60-5 · 6,5 A
- [x] LED-controller — besteld, wordt verstuurd door ALLNET China — QuinLED Dig-Quad v3 · LAN

## Beveiliging

*tussen de voeding en al het andere*

- [ ] **ATO-steekzekeringen, 3 A (violet)** — `ATO / ATC standaard · × 4`  
  Eén per uitgang. De Dig-Quad kan tot 10 A per klem leveren; jouw vier zijden trekken elk nooit meer dan 1,25 A zodra de begrenzer per uitgang ingesteld is. **Kijk eerst op de print:** heeft jouw v3 een eigen verwisselbare zekering per uitgang, koop dan 3 A in dat type.
- [ ] **ATO-steekzekering, 7,5 A (bruin)** — `ATO / ATC standaard · × 1`  
  Op de hoofd-DC-toevoer, tussen de voeding en de controller. Gekozen om de 1,5 mm² kabel te beschermen, niet de voeding.
- [ ] **Zekeringhouders, inline** — `voor ATO-steekzekering · × 5`  
  Voor steekzekeringen, schroef- of boutmontage. Vijf in totaal — vier uitgangen en de toevoer. Maar één, voor de toevoer, als de print zijn uitgangen zelf zekert: wacht op de print voordat je de andere vier koopt.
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

## Voor de controller

*zorg dat dit klaarligt op de dag dat hij binnenkomt*

- [ ] **Ethernet-patchkabel** — `Cat 5e of beter · × 1`  
  Je hebt de LAN-versie genomen, de juiste keuze binnen een aluminium frame — maar er moet nu wel een kabel liggen tot waar het frame staat.
- [ ] **USB-kabel om te flashen** — `per boardrevisie · × 1`  
  Kijk eerst welke connector jouw v3-board heeft — de QuinLED-documentatie vermeldt dat per revisie. Eén keer nodig, om WLED erop te zetten.
- [ ] **Multimeter** — `met doorgangspieper · × 1`  
  Sla over als je er een hebt. De stappen 04, 07 en 10 van de bouw kunnen niet zonder.

## Optioneel — handig om te hebben

*niet nodig om hem te laten werken; hierboven niet meegeteld*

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

> ## Wat de test op de werkbank nodig heeft
>
> Voeding, controller en de strip die je al hebt, en van deze lijst: de hele netkant, de apparaatingang met zijn zekering, de kast, de aarddraad, de 1,5 mm²-kabel met de zekering van 7,5 A en zijn houder, de zekering van 3 A voor één uitgang, adereindhulzen, de USB- en de netwerkkabel en een multimeter. **Zet nooit netspanning op een losse HDR met een kaal kabeleind**: de inlaat gaat in de kast en eerst gaat de kast dicht. De andere drie zijden, het bijvoeden en de connectoren kunnen wachten.
>
> Volg § 08 van de bouwhandleiding, stap 01 tot en met 08. Flash WLED, zet de helderheidsbegrenzer **aan** met de begrenzer per uitgang op `1250 mA` per uitgang en *mA/LED* op 60 — samen `5000 mA`, zodat de voeding koel blijft in zijn kast met de ESP32 op dezelfde voeding — en laat één zijde branden.
>
> Dat bewijst de elektronica en beslecht het enige getal dat nog openstaat: tel de LED's in 10 cm en zet het aantal pixels per segment daarop. De advertentie claimt zowel 90 LED's/m als 100 pixels/m, en bij WS2813 is één LED één pixel — dus maar één van de twee kan kloppen.

------------------------------------------------------------------------

[Bouwhandleiding →](build-manual.nl.md) · 540 px · 135 per zijde · 5 V · HDR-60-5 · 6,5 A · ABL 4 × 1250 mA · Frame 150 × 150 cm
