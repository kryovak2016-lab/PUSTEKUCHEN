/* SPDX-License-Identifier: GPL-3.0-or-later
 * Copyright (C) 2026 swtdr34mz (PUSTEKUCHEN) */
#include "PluginEditor.h"
#include "SwtdGesture.h"
#include "WindowSize.h"
#include "UserPresets.h"
using namespace pkp; using juce::Colour;
namespace { const Colour LIGHT(0xffffb35c), INK(0xffd8d2c6); constexpr int FRAMES = 96;
const int ROW[10] = { AIR, LIFE, VIB, RATE, SLIDE, INHALE, WARM, ROOM, SIZE, VOL }; }
struct PustekuchenEditor::Panel : juce::Component
{
    struct Knob : juce::Component {
        Knob(Panel &pn, int pr) : panel(pn), param(pr) { setMouseCursor(juce::MouseCursor::UpDownResizeCursor); }
        bool hitTest(int x, int y) override { return juce::Point<float>((float)x, (float)y).getDistanceFrom({ 46, 46 }) < 40; }
        void paint(juce::Graphics &g) override {
            drawn = panel.proc.param(param)->getValue(); const int i = juce::jlimit(0, FRAMES - 1, juce::roundToInt(drawn * (FRAMES - 1))); g.setImageResamplingQuality(juce::Graphics::highResamplingQuality);
            g.drawImage(panel.frame(i), juce::Rectangle<float>(0, 0, 104, 104)); if (panel.proc.midiLearn.isLearning(panel.proc.param(param)->getParameterIndex())) { g.setColour(LIGHT); g.drawEllipse(8, 8, 76, 76, 2.5f); } }
        void mouseEnter(const juce::MouseEvent &) override { panel.show(param); } void mouseExit(const juce::MouseEvent &) override { if (!open) panel.show(-1); }
        void mouseDown(const juce::MouseEvent &e) override { auto *p = panel.proc.param(param); if (e.mods.isPopupMenu()) { swtd::MidiLearn::showMenuFor(*this, p); return; } start = p->getValue(); open = true; swtd::gestureBegin(p); }
        void mouseDrag(const juce::MouseEvent &e) override { if (!open) return; auto *p = panel.proc.param(param); const float v = juce::jlimit(0.f, 1.f, start - (float)e.getDistanceFromDragStartY() / (e.mods.isShiftDown() ? 1100.f : 240.f)); if (std::abs(v - p->getValue()) > 1e-6f) p->setValueNotifyingHost(v); }
        void mouseUp(const juce::MouseEvent &) override { if (!open) return; open = false; swtd::gestureEnd(panel.proc.param(param)); if (!isMouseOver()) panel.show(-1); }
        void mouseDoubleClick(const juce::MouseEvent &e) override { if (e.mods.isPopupMenu()) return; auto *p = panel.proc.param(param); swtd::gestureTouch(this, p); p->setValueNotifyingHost(p->getDefaultValue()); start = p->getValue(); }
        void mouseWheelMove(const juce::MouseEvent &, const juce::MouseWheelDetails &w) override { const int s = swtd::wheelSteps(this, w); if (s == 0) return; auto *p = panel.proc.param(param); const float v = juce::jlimit(0.f, 1.f, p->getValue() + (float)s * .02f); if (std::abs(v - p->getValue()) < 1e-6f) return; swtd::gestureTouch(this, p); p->setValueNotifyingHost(v); }
        Panel &panel; const int param; float start = 0, drawn = -1; bool open = false; };
    struct Key : juce::Component {      /* picks one value of a choice */
        Key(Panel &pn, int pr, int v, juce::String t) : panel(pn), param(pr), val(v), text(std::move(t)) { setMouseCursor(juce::MouseCursor::PointingHandCursor); }
        bool lit() const { return juce::roundToInt(panel.proc.value(param)) == val; }
        void paint(juce::Graphics &g) override { was = lit(); auto r = getLocalBounds().toFloat().reduced(3); g.setColour(Colour(0xff060606)); g.fillRoundedRectangle(r.translated(0, 1.5f), 5); g.setGradientFill(juce::ColourGradient(was ? Colour(0xff4a3014) : Colour(0xff2b2926), 0, r.getY(), was ? Colour(0xff2c1c0a) : Colour(0xff1c1a18), 0, r.getBottom(), false)); g.fillRoundedRectangle(r, 5); g.setColour(was ? LIGHT.withAlpha(.75f) : Colour(0xff45413b)); g.drawRoundedRectangle(r, 5, 1.1f); g.setColour(was ? Colour(0xffffd9a8) : INK.withAlpha(.82f)); g.setFont(panel.font(14.5f)); g.drawFittedText(text, getLocalBounds().reduced(8, 4), juce::Justification::centred, 2, .8f); }
        void mouseDown(const juce::MouseEvent &e) override { auto *p = panel.proc.param(param); if (e.mods.isPopupMenu()) { swtd::MidiLearn::showMenuFor(*this, p); return; } int to = param == MPE || param == MODE ? (lit() ? (param == MPE ? 1 - val : val) : val) : val; swtd::gestureTouch(this, p); p->setValueNotifyingHost(p->convertTo0to1((float)to)); }
        Panel &panel; const int param, val; const juce::String text; bool was = false; };
    explicit Panel(PustekuchenProcessor &p) : proc(p) {
        setSize(W, H); setOpaque(true); const auto m = pics::data("BarlowSemiBold_ttf"); face = juce::Typeface::createSystemTypefaceFor(m.getData(), m.getSize()); tag = pics::load("swtdr34mztag_png");
        const auto sheet = pics::unpack(pics::load("knobs_jpg")), mask = pics::unpack(pics::load("knobs_alpha_png")); const int q = mask.w;
        for (int i = 0; i < FRAMES; i++) { juce::Image im(juce::Image::ARGB, q, q, true, juce::SoftwareImageType()); juce::Image::BitmapData b(im, juce::Image::BitmapData::writeOnly); const int ox = i % 12 * q, oy = i / 12 * q;
            for (int y = 0; y < q; y++) for (int x = 0; x < q; x++) { const uint8_t *c = &sheet.p[(size_t)(((oy + y) * sheet.w + ox + x) * 3)]; const int a = mask.p[(size_t)((y * q + x) * 3)]; ((juce::PixelARGB *)b.getPixelPointer(x, y))->setARGB((uint8_t)a, (uint8_t)(c[0] * a / 255), (uint8_t)(c[1] * a / 255), (uint8_t)(c[2] * a / 255)); } frames.push_back(im); }
        for (int i = 0; i < NINSTR; i++) { auto *k = keys.add(new Key(*this, INST, i, instName(i))); k->setBounds(40 + (i % 5) * 204, 112 + (i / 5) * 50, 204, 46); addAndMakeVisible(k); }
        auto *a = keys.add(new Key(*this, MODE, 0, "SOLO")); a->setBounds(40, 226, 102, 42); auto *b = keys.add(new Key(*this, MODE, 1, "POLY")); b->setBounds(142, 226, 102, 42); auto *c = keys.add(new Key(*this, MPE, 1, "MPE")); c->setBounds(958, 226, 102, 42); for (auto *k : { a, b, c }) addAndMakeVisible(k);
        for (int i = 0; i < 10; i++) { auto *k = knobs.add(new Knob(*this, ROW[i])); k->setBounds(120 + (i % 5) * 215 - 46, 306 + (i / 5) * 124 - 2, 104, 104); addAndMakeVisible(k); } }
    const juce::Image &frame(int i) const { return frames[(size_t)i]; }
    juce::Font font(float h) const { return juce::Font(juce::FontOptions(face)).withHeight(h).withExtraKerningFactor(.05f); }
    void show(int p) { shown = p; repaint(DISPLAY); }
    juce::String soundName() const { const auto u = proc.userName(); return u.isNotEmpty() ? u : proc.getProgramName(proc.program); }
    void paint(juce::Graphics &g) override {
        g.setGradientFill(juce::ColourGradient(Colour(0xff242220), 0, 0, Colour(0xff121110), 0, (float)H, false)); g.fillAll(); g.setColour(Colour(0xff34302b)); g.drawLine(40, 284, 1060, 284, 1.f);
        g.setColour(INK); g.setFont(font(34)); g.drawText("PUSTEKUCHEN", 40, 34, 330, 44, juce::Justification::centredLeft); g.setColour(LIGHT.withAlpha(.8f)); g.setFont(font(14)); g.drawText("LISTENING VERSION", 44, 76, 300, 18, juce::Justification::centredLeft);
        g.setOpacity(.8f); g.drawImage(tag, juce::Rectangle<float>(872, 42, 188, 28), juce::RectanglePlacement::xRight | juce::RectanglePlacement::yMid); g.setOpacity(1);
        auto d = DISPLAY.toFloat(); g.setColour(Colour(0xff0a0705)); g.fillRoundedRectangle(d, 5); g.setColour(Colour(0xff3c342a)); g.drawRoundedRectangle(d, 5, 1); g.setColour(Colour(0xffffc271)); g.setFont(font(21));
        g.drawFittedText(shown >= 0 ? juce::String(DEF[shown].name) + "   " + shownAs(shown, proc.value(shown)) : note.isNotEmpty() ? note : soundName(), DISPLAY.reduced(40, 2), juce::Justification::centred, 1, .7f);
        for (int s : { -1, 1 }) { const float x = s < 0 ? d.getX() + 20 : d.getRight() - 20, y = d.getCentreY(); juce::Path t; t.addTriangle(x - (float)s * 5, y - 8, x - (float)s * 5, y + 8, x + (float)s * 7, y); g.fillPath(t); }
        g.setColour(INK.withAlpha(.75f)); g.setFont(font(14)); g.drawText("BREATH", 268, 226, 70, 42, juce::Justification::centredLeft); auto m = METER.toFloat(); g.setColour(Colour(0xff0a0705)); g.fillRoundedRectangle(m, 4); g.setGradientFill(juce::ColourGradient(LIGHT.withAlpha(.45f), m.getX(), 0, Colour(0xffffdcae), m.getRight(), 0, false)); if (level > .01f) g.fillRoundedRectangle(m.reduced(2).withWidth((m.getWidth() - 4) * juce::jmin(1.f, level)), 3);
        g.setColour(INK); g.setFont(font(16)); for (int i = 0; i < 10; i++) g.drawText(DEF[ROW[i]].name, 120 + (i % 5) * 215 - 90, 306 + (i / 5) * 124 + 90, 180, 20, juce::Justification::centred); }
    void mouseDown(const juce::MouseEvent &e) override { const auto at = e.getPosition(); if (!DISPLAY.contains(at)) return; if (at.x < DISPLAY.getX() + 40) step(-1); else if (at.x > DISPLAY.getRight() - 40) step(1); else menu(); }
    void step(int d) { const auto own = userpresets::names(); const int f = proc.getNumPrograms(), n = f + own.size(); const auto u = proc.userName(); const int at = u.isNotEmpty() && own.contains(u) ? f + own.indexOf(u) : proc.program.load(), to = (at + d + n) % n; if (to < f) proc.setCurrentProgram(to); else userpresets::load(proc, own[to - f]); }
    void menu() {
        const auto own = userpresets::names(); const auto u = proc.userName(); juce::PopupMenu m; for (int i = 0; i < proc.getNumPrograms(); i++) m.addItem(100 + i, proc.getProgramName(i), true, u.isEmpty() && i == proc.program);
        if (!own.isEmpty()) { m.addSectionHeader("YOUR SOUNDS"); for (int i = 0; i < own.size(); i++) m.addItem(1000 + i, own[i], true, own[i] == u); } m.addSeparator(); m.addItem(1, "Save as..."); m.addItem(2, "Open the folder"); juce::Component::SafePointer<Panel> me(this);
        m.showMenuAsync(juce::PopupMenu::Options().withTargetScreenArea(localAreaToGlobal(DISPLAY)), [me, own](int r) { if (me == nullptr || r == 0) return; auto &p = me->proc; if (r >= 1000) userpresets::load(p, own[r - 1000]); else if (r >= 100) p.setCurrentProgram(r - 100); else if (r == 2) { userpresets::folder().createDirectory(); userpresets::folder().startAsProcess(); } else me->ask(); }); }
    void ask() { auto *w = new juce::AlertWindow("Save the sound", "Name:", juce::MessageBoxIconType::NoIcon, this); w->addTextEditor("n", proc.userName()); w->addButton("Save", 1, juce::KeyPress(juce::KeyPress::returnKey)); w->addButton("Cancel", 0, juce::KeyPress(juce::KeyPress::escapeKey)); juce::Component::SafePointer<Panel> me(this); w->enterModalState(true, juce::ModalCallbackFunction::create([me, w](int r) { if (me != nullptr && r == 1) { me->note = userpresets::save(me->proc, w->getTextEditorContents("n"), me->proc.userName()).isNotEmpty() ? "SAVED" : "NOT SAVED"; me->noteEnd = juce::Time::getMillisecondCounterHiRes() + 1300; } }), true); }
    void tick() { for (auto *k : knobs) if (std::abs(proc.param(k->param)->getValue() - k->drawn) > 1e-5f || proc.midiLearn.isLearning(proc.param(k->param)->getParameterIndex())) { k->repaint(); if (shown == k->param) repaint(DISPLAY); } for (auto *k : keys) if (k->was != k->lit()) k->repaint(); if (note.isNotEmpty() && juce::Time::getMillisecondCounterHiRes() > noteEnd) { note = {}; repaint(DISPLAY); } if (seen != soundName()) { seen = soundName(); repaint(DISPLAY); } const float b = proc.blowing(), l = level + (b - level) * .35f; if (std::abs(l - level) > .002f) { level = l; repaint(METER); } }
    PustekuchenProcessor &proc; juce::Typeface::Ptr face; juce::Image tag; std::vector<juce::Image> frames; juce::OwnedArray<Knob> knobs; juce::OwnedArray<Key> keys; int shown = -1; float level = 0; juce::String seen, note; double noteEnd = 0;
    static const juce::Rectangle<int> DISPLAY, METER;
};
const juce::Rectangle<int> PustekuchenEditor::Panel::DISPLAY(390, 36, 440, 42), PustekuchenEditor::Panel::METER(340, 239, 594, 16);
PustekuchenEditor::PustekuchenEditor(PustekuchenProcessor &p) : AudioProcessorEditor(p), panel(std::make_unique<Panel>(p)), proc(p)
{
    addAndMakeVisible(*panel); setResizable(true, true); setResizeLimits(W / 2, H / 2, W * 2, H * 2); getConstrainer()->setFixedAspectRatio((double)W / H); double s = proc.uiScale > .1 ? proc.uiScale : winsize::last(0);
    if (auto *d = juce::Desktop::getInstance().getDisplays().getPrimaryDisplay()) { const auto a = d->userArea; const double part = s > .1 ? .92 : .7, most = juce::jmin(a.getWidth() * part / W, a.getHeight() * part / H); s = s > .1 ? juce::jmin(s, most) : juce::jmin(1.0, most); }
    s = juce::jlimit(.5, 2.0, s <= .1 ? .9 : s); setSize(juce::roundToInt(W * s), juce::roundToInt(H * s)); ready = true; startTimerHz(40);
}
PustekuchenEditor::~PustekuchenEditor() { stopTimer(); if (proc.uiScale > .1) winsize::remember(proc.uiScale); }
void PustekuchenEditor::paint(juce::Graphics &g) { g.fillAll(Colour(0xff121110)); }
void PustekuchenEditor::resized() { const float s = (float)getWidth() / (float)W; panel->setTransform(juce::AffineTransform::scale(s)); panel->setTopLeftPosition(0, 0); if (ready) proc.uiScale = s; }
void PustekuchenEditor::timerCallback() { panel->tick(); }
