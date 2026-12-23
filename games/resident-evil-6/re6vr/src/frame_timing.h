// frame_timing.h - vr_mod_genAI port: one copy per frame, and where the frame time goes.
//
// Measured on 2026-12-23: RE6 ends TWO scenes per presented frame, so the EndScene copy ran twice
// (78 copies/s at 39 fps, 3.7 ms each) although only the last picture is ever shown.
//
// All calls come from the thread that owns the game's device (EndScene and Present).
#pragma once
#include <windows.h>

#include "log.h"

namespace re6vr {
namespace frame_timing {

inline double now_ms() {
    static LARGE_INTEGER freq = {};
    if (!freq.QuadPart) QueryPerformanceFrequency(&freq);
    LARGE_INTEGER t = {};
    QueryPerformanceCounter(&t);
    return 1000.0 * (double)t.QuadPart / (double)freq.QuadPart;
}

struct State {
    int scenes = 0;                 // EndScene calls since the last Present
    int history[8] = {0};           // the same count for the last eight frames
    int slot = 0;
    double frame_start = 0.0;
    double frame = 0.0, copy = 0.0, wait = 0.0, submit = 0.0, present = 0.0;
    double worst_frame = 0.0;
    int copies = 0, scene_total = 0, frames = 0;
};
inline State g;

// Called once per EndScene. True when this scene may be the frame's last one: the copy starts at
// the SMALLEST count seen in the last eight frames, so a frame with more scenes than usual is
// copied again (as before this change) and the finished picture always wins.
inline bool scene_should_copy() {
    ++g.scenes;
    int least = g.history[0];
    for (int i = 1; i < 8; ++i) {
        if (g.history[i] < least) least = g.history[i];
    }
    return g.scenes >= least;
}

inline void add_copy(double ms) { g.copy += ms; ++g.copies; }
inline void add_wait(double ms) { g.wait += ms; }
inline void add_submit(double ms) { g.submit += ms; }
inline void add_present(double ms) { g.present += ms; }

// Called once per Present, after the real Present returned.
inline void frame_done() {
    // A Present without any EndScene (minimised window) says nothing about the usual count.
    if (g.scenes > 0) {
        g.history[g.slot] = g.scenes;
        g.slot = (g.slot + 1) & 7;
    }
    g.scene_total += g.scenes;
    g.scenes = 0;
    const double now = now_ms();
    if (g.frame_start > 0.0) {
        const double ms = now - g.frame_start;
        g.frame += ms;
        if (ms > g.worst_frame) g.worst_frame = ms;
        ++g.frames;
    }
    g.frame_start = now;
    if (g.frames < 300) return;
    const double n = (double)g.frames;
    const double other = g.frame - g.copy - g.submit - g.present;
    VRLOG("timing: frame %.2f ms (worst %.1f) = game %.2f + copy %.2f + headset wait %.2f + "
          "rest of submit %.2f + present %.2f | %.2f scenes, %.2f copies per frame",
          g.frame / n, g.worst_frame, other / n, g.copy / n, g.wait / n,
          (g.submit - g.wait) / n, g.present / n, g.scene_total / n, g.copies / n);
    g.frame = g.copy = g.wait = g.submit = g.present = g.worst_frame = 0.0;
    g.copies = g.scene_total = g.frames = 0;
}

} // namespace frame_timing
} // namespace re6vr
