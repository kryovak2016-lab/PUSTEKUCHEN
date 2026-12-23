/* SPDX-License-Identifier: GPL-3.0-or-later
 * Copyright (C) 2026 swtdr34mz (PUSTEKUCHEN) */
/* The panel of the listening versions: everything to play with, not yet the instrument's own look. */
#pragma once
#include "PluginProcessor.h"
#include "Pictures.h"
class PustekuchenEditor : public juce::AudioProcessorEditor, private juce::Timer
{
public:
    static constexpr int W = 1100, H = 560;
    explicit PustekuchenEditor(PustekuchenProcessor &);
    ~PustekuchenEditor() override;
    void paint(juce::Graphics &) override; void resized() override;
    struct Panel; std::unique_ptr<Panel> panel;
private:
    void timerCallback() override;
    PustekuchenProcessor &proc; bool ready = false;
    JUCE_DECLARE_NON_COPYABLE_WITH_LEAK_DETECTOR(PustekuchenEditor)
};
