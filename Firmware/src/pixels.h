#pragma once
#include "board.h"
#ifndef HOST_TEST
#include <esp_arduino_version.h>
#if ESP_ARDUINO_VERSION_MAJOR >= 3
#include <esp32-hal-rmt.h>
using Symbol = rmt_data_t;
#else
#include <driver/rmt.h>
using Symbol = rmt_item32_t;
#endif
#endif

namespace bridge {
struct Pixels {
    uint8_t data[64][3] = {};
    bool ready = false;
    void begin() {
#ifdef HOST_TEST
        ready = true;
#elif ESP_ARDUINO_VERSION_MAJOR >= 3
        ready = rmtInit(rgb, RMT_TX_MODE, RMT_MEM_NUM_BLOCKS_1, 20000000);
#else
        rmt_config_t cfg = RMT_DEFAULT_CONFIG_TX((gpio_num_t)rgb, RMT_CHANNEL_0);
        cfg.clk_div = 4;
        ready = rmt_config(&cfg) == ESP_OK && rmt_driver_install(RMT_CHANNEL_0, 0, 0) == ESP_OK;
#endif
    }
    bool show() {
        if (!ready)
            return false;
#ifndef HOST_TEST
        static Symbol frame[64 * 24];
        int n = 0;
        for (auto &color : data)
            for (auto value : color) {
                for (int mask = 128; mask; mask >>= 1) {
                    Symbol &s = frame[n++];
                    s.level0 = 1;
                    s.duration0 = (value & mask) ? 16 : 7;
                    s.level1 = 0;
                    s.duration1 = 25 - s.duration0;
                }
            }
#if ESP_ARDUINO_VERSION_MAJOR >= 3
        bool ok = rmtWrite(rgb, frame, n, 10);
#else
        bool ok = rmt_write_items(RMT_CHANNEL_0, frame, n, false) == ESP_OK &&
                  rmt_wait_tx_done(RMT_CHANNEL_0, pdMS_TO_TICKS(10)) == ESP_OK;
#endif
        delayMicroseconds(320);
        if (!ok)
            ready = false;
#endif
        return ready;
    }
};
} // namespace bridge
