# HANDOFF - PUSTEKUCHEN (woodwinds, all computed, no samples)

## State
- Plugin (VST3/AU/LV2/Standalone, code Pstk) runs; with its own panel: an open case of eight 3D woodwinds whose keys follow the fingering, a dandelion that loses seeds to the breath, a grenadilla deck. PR #1 with `test` + `hold`.
- 10 instruments: 5 flutes (concert .. contrabass), oboe, cor anglais, bassoon, DEEP CHOIR, ENSEMBLE. SOLO binds and slides, POLY plays chords.
- Start values: bass flute, solo, slide .6. MPE on: bend 48 semitones, pressure = breath and speed of the slide.

## Decided
- The panel's look is approved (23.12.2026): keep it, only add to it.
- DEEP CHOIR (round 2, no. 2) is the signature: its sound never changes. ENSEMBLE stays. Bassoon and bass flute are good.
- No piccolo, no heckelphone. Reeds only pull a note with the lips (short), they never slide long. Pressure hurries a slide, never holds it.
- More air and life for the reeds (they sounded loveless).

## Code
- `dsp/wind.h, tones.h, engine.h`: tube engine (choir). After a change there run `tools/calibrate.cpp` again (`tuning.inc`).
- `dsp/alive.h`: solo engine, 48 overtones that each live on their own, measured levels (`measured.inc`), air, slide.
- `src/PluginProcessor.cpp`: who plays which key (`play`), MIDI, breath, common level. `src/PluginEditor.cpp`: panel.
- Test: `cmake -B build-tools -DPK_TOOLS=ON`, target `pk_test [picture dir]`: start values, tuning at 44.1/48/96 kHz, slides, MPE, wild playing, state.

## Panel
- Section zoom: `src/SectionZoom.h` (the usual one, at most 2.4 times), `Panel::sections`; the front is made a second time, larger, while zoomed (`Panel::fit`, `Look`).
- Tooltips and manual text are generated: homepage `tools/manuals/content.py`, then `tips.py` and `mantext.py`. Do not edit `TipsText.h` / `ManualText.h`.
- `tools/design/winds.py` (open|half|closed|ids|seeds|map), `front.py` (panel|knob), then `assets.py RENDERDIR ../../res/gui` (also writes `src/Keys.h`). `pip install bpy scipy`, about 60 minutes on two cores (100 %, 72 samples; knob 40).
- The layout stands twice: front.py and src/PluginEditor.cpp. `Case` mixes three pictures per key and lights the chosen instrument by `who0..2.png`; fingerings in `Case::fingers`.

## Open
- Feedback on test version 3 (sound: slide under the fingers, amount of air, life of the reeds, which low flutes stay).
- NEXT, after the okay: independent check, remove `test` (the full build, Mac too), then `hold`: release 1.0. The sounds DEEP CHOIR, ENSEMBLE and BASSOON are the three SIGNATURE sounds.
- Homepage: branch `pustekuchen-1.0` there holds the card and the manual; merge it with the release and run `gen_index.py`. Discord follows by itself.
- Not checked: a real MPE keyboard, a DAW, Mac.
