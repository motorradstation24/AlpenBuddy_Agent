# Energiebilanz am Hang

<a id="bilanz"></a>

## Bilanzraum und Vorzeichen

**A · P2 G10** Alle Flüsse positiv **in** die betrachtete Schneesäule, in W m⁻². Eine nützliche Bilanz für eine ebene Bezugsfläche ist

**Q = (1 − α) K↓ + ε (L↓ − σ Tₛ⁴) + H + LE + QRegen + QBoden.**

Tₛ in Kelvin, σ ≈ 5,67 × 10⁻⁸ W m⁻² K⁻⁴. K und L stehen für kurz- und langwellige Strahlung, α für Breitbandalbedo, ε für den langwelligen Emissionsgrad. Graue, opake Oberfläche angenommen. Wenn auf- und abwärts gerichtete Komponenten gemessen sind, ihre Differenzen verwenden und die Reflexion nicht nochmals abziehen. Ein Oberflächenmodell ersetzt den Bodenfluss durch den Leitungsfluss zur darunterliegenden Schicht und trennt eindringende Kurzwelleneinstrahlung ab. Interne Wärmeleitung darf in der Gesamtbilanz nicht doppelt auftauchen.

**Langwelliges Rechenbeispiel.** L↓ bezeichnet die gesamte einfallende langwellige Strahlung. Bei einer opaken grauen Oberfläche ist L↑ = εσTₛ⁴ + (1 − ε)L↓. Die Differenz L↓ − L↑ ergibt den Term in der Bilanz. Wird bereits absorbierte Leistung geliefert, deren Emissionsgradfaktor nicht erneut anwenden. [Hock 2005, S. 374, langwellige Ausstrahlung](https://www.atmos.albany.edu/daes/atmclasses/atm551/OtherReadingMaterials/Hock_ProgPhysGeogr-2005.pdf#page=13).

Für die Demonstrationswerte ε = 0,95, L↓ = 300 W/m² und Tₛ = 273,15 K ergibt sich L↑ ≈ 314,86 W/m² einschließlich 15 W/m² Reflexion. Langwellig netto sind es −14,86 W/m². Bei sonst +10 W/m² verliert die Oberfläche netto 4,86 W/m². Die Beispielwerte beschreiben keine reale Messstelle.

**Materialbezug.** An einer Wand zählen die Flüsse senkrecht zur lokalen Fläche, die sichtbaren Himmels- und Geländeanteile und der Austausch mit der Unterlage. Für eine Hautbilanz nur die dort absorbierte Kurzwelleneinstrahlung ansetzen. Bei einem [fließenden Wasserfilm](../waterfall_ice/B.md) den Wärmetransport mit dem Wasser einbeziehen. Ein Temperaturverlauf allein liefert die Flüsse nicht. Bei Phasenwechsel kann die Temperatur nahezu gleich bleiben, während sich der Flüssigwasseranteil ändert.

**A · P2 G10** Über die Zeit integriertes Q verändert die innere Energie einschließlich Phasenanteil. Bei Massenaustausch auch Enthalpie von Neuschnee, verwehtem Material und abfließendem Wasser konsistent behandeln. In einer ideal schon schmelzbereiten Säule wären 100 W m⁻² über drei Stunden 1,08 MJ m⁻², höchstens etwa 3,2 mm Schmelzwasser aus diesem Energiebeitrag bei Lf ≈ 334 kJ kg⁻¹. Das ergibt weder Einsinktiefe noch Zeitpunkt des Festigkeitsverlusts.

## Treiber auseinanderhalten

| Beitrag | Physik und räumliche Interpretation | Häufiger Fehler |
|---|---|---|
| Sonne | Direktstrahlung senkrecht zum Strahl mit positivem Kosinus des Einfallswinkels auf die Hangfläche projizieren, bei Horizontabschattung direkten Anteil null setzen. Diffuse Himmelsstrahlung und Reflexion von Nachbarhängen bleiben. | Horizontale Globalstrahlung als Direktstrahlung behandeln oder ein zweites Mal projizieren. |
| Albedo | Frische helle Oberflächen reflektieren meist stark. Kornwachstum, Feuchte und Verunreinigung können die Absorption erhöhen. Ein dünner weißer Überzug verändert die Bilanz, ohne die Unterlage mechanisch zu ersetzen. | Aus Helligkeit eines automatisch belichteten Fotos einen Albedowert ableiten. |
| Langwelle | Kalter klarer Himmel begünstigt Nettoverlust. Tiefe warme, optisch dichte Wolken, Waldkronen oder nahe Felswände erhöhen häufig die Gegenstrahlung. Wolkenbasis, Temperatur, Wassergehalt und sichtbarer Himmelsanteil zählen. | Gleiche Gesamtbewölkung mit gleicher Auskühlung gleichsetzen. |
| Fühlbare Wärme H | Näherung ρLuft cp CH U (Tₐ − Tₛ). Wind verstärkt den Austausch. Schichtung, Rauigkeit und Messhöhe ändern CH. | Jeden Wind als Kühlung behandeln. |
| Latente Wärme LE | Näherung ρLuft L CE U (qₐ − qsat(Tₛ)). q ist spezifische Feuchte. Bezugsphase Eis oder Wasser und die passende latente Wärme auswählen. Sublimation und Verdunstung kosten Energie, Deposition und Kondensation liefern Energie. | Relative Feuchte ohne Temperatur oder Sättigungsbezug vergleichen. |
| Regen | Für flüssigen Regen auf einer Schneeoberfläche bei 0 °C näherungsweise Massenfluss × Wärmekapazität Wasser × Temperaturdifferenz. 10 mm Regen bei +5 °C bringen rund 209 kJ m⁻² fühlbare Wärme. Direkter Wasser- und Lasteintrag sowie gleichzeitig feuchtwarme Luft können viel wichtiger sein. | Gefrierwärme zusätzlich zur schon bilanzierten Phasenänderung buchen. |

**A/B · P2 H1 B9 D7 B1** Die Bulkformeln zeigen Richtung und Größenabhängigkeit. Ohne Transferkoeffizienten, Luftdruck, Windprofil und Strahlung bleibt eine qualitative Diagnose. Taupunkt beschreibt Sättigung über Wasser. Für eine unterkühlte Eisfläche ist der Reifpunkt bzw. der Vergleich der Dampfdrücke über Eis nötig. Hohe relative Feuchte in sehr kalter Luft kann wenig absolute Feuchte bedeuten.

## Wenn das Thermometer in die Irre führt

1. **Milde, klare, trockene Nacht.** Bei negativem Strahlungssaldo und schwachem Zustrom warmer Luft kann nasser Schnee auch bei positiver Lufttemperatur gefrieren. Sinkendes Tₛ stützt die Hypothese. Eine Schmelzfläche kann während des Gefrierens lange nahe null bleiben.
2. **Kurz Frost nach nassem Tag.** Tiefe Wolken, warmer Unterbau und Gefrierwärme begrenzen die Verfestigung. Trotz realer Oberflächenkühlung kann nur ein dünner Deckel entstehen oder die Fläche nass bleiben.
3. **Föhn nach Schneefall.** Milde turbulente Luft kann Wärme eintragen, trockene Luft kann durch Sublimation gegenwirken. Gleichzeitige Umlagerung verändert Masse und Rauigkeit. Luvstau, Kamm und abgeschirmter Talboden getrennt beurteilen.
4. **Inversion.** Kaltluft am Talgrund, mildes Hangband und höher erneut Frost sind möglich. Auflösung durch Wind kann die Temperatur abrupt ändern. Kein fester Temperaturabfall pro Höhenmeter. Niederschlagsabkühlung kann die Schneegrenze zusätzlich senken.

**A/B/C · P2 H1 G8 I1 C10** Für eine Aussage über die Tragfähigkeit zusätzlich [Krusten](melt_freeze_cycles.md) und [Firn](firn.md) heranziehen.

---

**Quellen dieses Kapitels** · [B1](../research/ski_sources.md#b1) · [B9](../research/ski_sources.md#b9) · [C10](../research/ski_sources.md#c10) · [D7](../research/ski_sources.md#d7) · [G8](../research/ski_sources.md#g8) · [G10](../research/ski_sources.md#g10) · [H1](../research/ski_sources.md#h1) · [I1](../research/ski_sources.md#i1) · [P2](../research/ski_sources.md#p2)
