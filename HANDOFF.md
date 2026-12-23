# HANDOFF - PUSTEKUCHEN (woodwinds, all computed, no samples)

## State
- Plugin (VST3/AU/LV2/Standalone, code Pstk) runs; panel is a LISTENING VERSION only (NACHTEULE's knobs), PR with `test` + `hold`.
- 10 instruments: 5 flutes (concert .. contrabass), oboe, cor anglais, bassoon, DEEP CHOIR, ENSEMBLE. SOLO binds and slides, POLY plays chords.
- Start values: bass flute, solo, slide .6. MPE on: bend 48 semitones, pressure = breath and speed of the slide.

## Decided
- DEEP CHOIR (round 2, no. 2) is the signature: its sound never changes. ENSEMBLE stays. Bassoon and bass flute are good.
- No piccolo, no heckelphone. Reeds only pull a note with the lips (short), they never slide long. Pressure hurries a slide, never holds it.
- More air and life for the reeds (they sounded loveless).

## Code
- `dsp/wind.h, tones.h, engine.h`: tube engine (choir). After a change there run `tools/calibrate.cpp` again (`tuning.inc`).
- `dsp/alive.h`: solo engine, 48 overtones that each live on their own, measured levels (`measured.inc`), air, slide.
- `src/PluginProcessor.cpp`: who plays which key (`play`), MIDI, breath, common level. `src/PluginEditor.cpp`: panel.
- Test: `cmake -B build-tools -DPK_TOOLS=ON`, target `pk_test [picture dir]`: start values, tuning at 44.1/48/96 kHz, slides, MPE, wild playing, state.

## Open
- Feedback on the listening version; which low flutes stay; amount of air.
- Then: photorealistic panel, 3 SIGNATURE presets, help/tooltips, Ko-fi, welcome card, manual, icon, homepage card, release 1.0 (`[major]`).
- Not checked: a real MPE keyboard, a DAW, Mac.
