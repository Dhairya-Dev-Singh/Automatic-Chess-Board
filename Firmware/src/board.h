#pragma once
#include <stdint.h>

namespace bridge {
constexpr int stepA = 16, dirA = 17, stepB = 18, dirB = 19, enableN = 23;
constexpr int magnet = 4, stopNCLoop = 21, rgb = 13;
constexpr int limit[2] = {32, 33}, selectPin[4] = {25, 26, 27, 14}, sense[4] = {36, 39, 34, 35};

// Zero-based squares, a1 = 0. A/B at the far edge, C/D rotated 180 degrees.
inline int squareAt(int tile, int channel) {
    int x = channel % 4, y = channel / 4;
    if (tile >= 2) {
        x = 3 - x;
        y = 3 - y;
    }
    if (tile == 1 || tile == 2)
        x += 4;
    return x + 8 * ((tile >= 2 ? 3 : 7) - y);
}
inline int pixelAt(int tile, int channel) {
    return 16 * tile + (channel & 4 ? channel : (channel ^ 3));
}
struct Calibration {
    uint32_t version;
    float steps[2], home[2], upper[2];
    int sign[2];
    bool valid() const {
        if (version != 1)
            return false;
        for (int i = 0; i < 2; i++) {
            if (!(steps[i] >= 10 && steps[i] <= 160 && home[i] >= -300 && home[i] <= -178 &&
                  upper[i] >= 175 && upper[i] <= 300 && (sign[i] == 1 || sign[i] == -1)))
                return false;
        }
        return true;
    }
};
} // namespace bridge
