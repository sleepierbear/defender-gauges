# Defender Revv gauge install checklist

Nov 24, 2026 · @Alex

What's still needed to fit two Revv 52 mm gauges to the 300Tdi. The Revv boost, oil temp, water temp and oil pressure sensors are already ordered; the EGT probe is already in the manifold.

## To buy

- [ ] **Revv Thermocouple Amplifier Kit** (A$79), complete with its 1 m K-type probe and 1/8 NPT bung. It replaces the existing EGT probe. Revv expects it to ship closer to mid-December.
- [ ] **Coolant temp port adaptor to 1/8 NPT.** The sensor needs its own port in the coolant flow, not a tee. Buy after measuring the thread.
- [ ] **Oil temp port adaptor to 1/8 NPT**, only if the ports on your filter sandwich plate aren't already 1/8 NPT. The oil pressure sensor goes in the plate too.
- [ ] **Boost tee and hose** into the wastegate line, sized to the Revv sensor's hose barb.
- [ ] **Thread sealant for NPT fittings.**
- [ ] **Fused ignition-switched feed and ground** for both gauges, plus a wire from the dimmer input to the dash lights.
- [ ] **Extension wire (0.5 mm²) and grommet**, only if the 1.5 m sensor looms don't reach the dash.
- [ ] **Resistors, 2.2 kΩ and 1.0 kΩ (¼ W)** for the battery-voltage divider.

## To check and set up

- [ ] **Boost channel:** set 0.5–4.5 V = −1 to 3 bar (relative), per Revv.
- [ ] **Pressure sensor looms:** +5 V is the orange wire, per Revv.
- [ ] **Volts divider:** 2.2 kΩ from the fused ignition feed to the turbo gauge's AIN1 (pin 9), 1.0 kΩ from that input to the turbo sensor ground (pin 14’s sensor leg). The gauge's inputs pull up to 5 V through about 3.2 kΩ, so the channel needs a two-point setting: linear, 0 V = −1.6 V, 5 V = 16.0 V, from measured 12.5 V → 4.0 V and 13.91 V → 4.4 V on pin 9. Checked against a multimeter: 13.9 V running, about 12.7 V after shutdown. The input tops out at about 16 V battery; for more range, change the 1.0 kΩ to 820 Ω and recalibrate.
- [ ] **Ask Rovers North:** is it OK to disconnect the volts and water gauges from the +3 harness while the fuel gauge stays?
- [ ] **Measure** the coolant sender port and the oil temp port threads.
- [ ] **Check** that Revv's probe and bung fit the EGR blanking plate, with the tip past the EGR pocket and clear of the manifold wall.
- [ ] **Pick a layout** (A–G) for the gauge faces.

## Sources

- [Revv Thermocouple Amplifier Kit](https://revvgauge.com/products/revvgauge)
- [Revv Boost Pressure Sensor](https://revvgauge.com/products/revvgauge-boost-pressure-sensor)
- [Revv Oil Pressure Sensor](https://revvgauge.com/products/revvgauge-oil-pressure-sensor)
- [Revv Coolant/Oil Temperature Sensor](https://revvgauge.com/products/revvgauge-coolant-temperature-sensor)
- [Revv install guide](https://revvgauge.com/pages/v1-install)
- [300Tdi oil pressure switch thread (LandyZone)](https://www.landyzone.co.uk/land-rover/oil-pressure-switch.110770)
- [EGT probe in the EGR blanking plate (AULRO)](https://www.aulro.com/afvb/technical-chatter/88649-does-look-like-right-stuff-egt-2-print.html)
- [Rovers North +3 gauge kit instructions](https://www.roversnorth.com/files/Graphics/instructions/RNDSKIT3i.pdf)
- [Defender Revv gauge wiring diagram](wiring-diagram.html)
