#include <Arduino.h>
#include <Preferences.h>
#ifndef HOST_TEST
#include <soc/gpio_reg.h>
#include <soc/soc.h>
#endif
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include "board.h"
#include "pixels.h"

using namespace bridge;
namespace {
constexpr unsigned linkMs = 1500, coilMs = 4000, idleMs = 30000;
constexpr float accel = 80, pullOff = 3;
Calibration cal{};
Pixels leds;
Preferences nv;
bool storage = false, armed = false, referenced = false, coil = false;
volatile bool opened = false;
const char *fault = nullptr;
uint32_t heartbeat, coilStart, activity;
int32_t x = 0, y = 0; // Cartesian position in calibrated steps
enum Phase { Idle, Travel, Release, Seek, Backoff, Latch, Clear };
Phase phase = Idle;
int axis = 0;
bool waiting = false;
uint32_t settleAt, homeStart;
struct Line {
    int32_t dx, dy, a, b, count, index, errorA, errorB;
    float stepMM, speed;
    uint32_t due;
} line;

// Classic ESP32 only. Both outputs are in GPIO bank 0. No UART or flash calls in ISR.
void IRAM_ATTR stopEdge() {
    opened = true;
#ifndef HOST_TEST
    REG_WRITE(GPIO_OUT_W1TC_REG, 1U << magnet);
    REG_WRITE(GPIO_OUT_W1TS_REG, 1U << enableN);
#else
    digitalWrite(magnet, LOW);
    digitalWrite(enableN, HIGH);
#endif
}
bool limitHit(int i) { return digitalRead(limit[i]) == LOW; }
void report(const char *s) {
    // Never wait for UART output while generating steps.
    if (Serial.availableForWrite() >= (int)strlen(s) + 2)
        Serial.println(s);
}
void magnetOff() {
    digitalWrite(magnet, LOW);
    coil = false;
}
void shutdown(const char *reason) {
    magnetOff();
    digitalWrite(enableN, HIGH);
    armed = referenced = waiting = false;
    phase = Idle;
    if (reason && !fault) {
        fault = reason;
        char buf[48];
        snprintf(buf, sizeof buf, "FAULT %s", fault);
        report(buf);
    }
}
bool guard() {
    uint32_t now = millis();
    if (opened || digitalRead(stopNCLoop))
        shutdown("ESTOP");
    else if (armed && now - heartbeat >= linkMs)
        shutdown("TIMEOUT");
    else if (coil && now - coilStart >= coilMs)
        shutdown("MAG_TIMEOUT");
    else if (armed && phase == Idle && now - activity >= idleMs)
        shutdown("IDLE");
    else if (armed && (phase == Travel || (phase == Idle && referenced)) &&
             (limitHit(0) || limitHit(1)))
        shutdown("LIMIT");
    return armed && !fault;
}
void pulse(bool a, bool b) {
    if (a)
        digitalWrite(stepA, HIGH);
    if (b)
        digitalWrite(stepB, HIGH);
    delayMicroseconds(4);
    digitalWrite(stepA, LOW);
    digitalWrite(stepB, LOW);
}
void direction(int a, int b) {
    digitalWrite(dirA, a * cal.sign[0] > 0);
    digitalWrite(dirB, b * cal.sign[1] > 0);
}
uint32_t interval() {
    // Symmetric trapezoid in path distance, triangular on short moves.
    int n = line.index + 1;
    if (line.count - line.index < n)
        n = line.count - line.index;
    float v = fminf(line.speed, sqrtf(2 * accel * line.stepMM * n));
    return (uint32_t)fmaxf(125, 1000000 * line.stepMM / v);
}
void moveTo(int32_t tx, int32_t ty, float speed) {
    line = {};
    line.dx = tx - x;
    line.dy = ty - y;
    line.a = line.dx + line.dy;
    line.b = line.dx - line.dy;
    line.count = abs(line.a) > abs(line.b) ? abs(line.a) : abs(line.b);
    if (!line.count) {
        report("DONE MOVE");
        return;
    }
    line.errorA = line.errorB = line.count / 2;
    line.stepMM = hypotf(line.dx / cal.steps[0], line.dy / cal.steps[1]) / line.count;
    line.speed = speed;
    direction(line.a, line.b);
    phase = Travel;
    line.due = micros() + interval();
}
void travelTick() {
    if ((int32_t)(micros() - line.due) < 0)
        return;
    line.errorA += abs(line.a);
    line.errorB += abs(line.b);
    bool a = line.errorA >= line.count, b = line.errorB >= line.count;
    if (a)
        line.errorA -= line.count;
    if (b)
        line.errorB -= line.count;
    pulse(a, b);
    if (++line.index == line.count) {
        x += line.dx;
        y += line.dy;
        phase = Idle;
        activity = millis();
        report("DONE MOVE");
    } else
        line.due = micros() + interval();
}
void homePhase(Phase p) {
    phase = p;
    waiting = false;
    int d = (p == Seek || p == Latch) ? -1 : 1;
    direction(d, axis ? -d : d);
    line.index = 0;
    float mm = p == Seek ? cal.upper[axis] - cal.home[axis] + 5 : p == Clear ? pullOff : 6;
    line.count = lroundf(mm * cal.steps[axis]);
    line.due = micros() + 1500;
}
void homeTick() {
    if (millis() - homeStart >= 120000) {
        shutdown("HOME_TIMEOUT");
        return;
    }
    if (axis == 1 && limitHit(0)) {
        shutdown("X_LIMIT");
        return;
    }
    bool hit = limitHit(axis);
    if (phase != Clear && hit == (phase == Seek || phase == Latch)) {
        if (!waiting) {
            waiting = true;
            settleAt = millis();
        }
        if (millis() - settleAt < 8)
            return;
        if (phase == Release)
            homePhase(Seek);
        else if (phase == Seek)
            homePhase(Backoff);
        else if (phase == Backoff)
            homePhase(Latch);
        else
            homePhase(Clear);
        return;
    }
    waiting = false;
    if (line.index >= line.count) {
        if (phase != Clear || hit) {
            shutdown(hit ? "SWITCH_STUCK" : "SWITCH_MISSING");
            return;
        }
        int32_t pos = lroundf(cal.home[axis] * cal.steps[axis]) + line.count;
        if (axis == 0) {
            x = pos;
            axis = 1;
            homePhase(limitHit(1) ? Release : Seek);
        } else {
            y = pos;
            phase = Idle;
            referenced = true;
            activity = millis();
            report("DONE HOME");
        }
        return;
    }
    if ((int32_t)(micros() - line.due) < 0)
        return;
    pulse(true, true);
    line.index++;
    float v = phase == Seek ? fminf(15, sqrtf(2 * accel * line.index / cal.steps[axis])) : 3;
    line.due = micros() + (uint32_t)(1000000 / (v * cal.steps[axis]));
}

uint64_t occupancy = 0, candidate = 0, sample = 0;
unsigned stable = 0, channel = 0;
uint32_t readAt;
bool scanning = false;
void scanTick() {
    if (coil || phase != Idle) {
        stable = 0;
        scanning = false;
        channel = 0;
        sample = 0;
        return;
    }
    if (!scanning) {
        for (int bit = 0; bit < 4; bit++)
            digitalWrite(selectPin[bit], (channel >> bit) & 1);
        scanning = true;
        readAt = micros() + 100;
    } else if ((int32_t)(micros() - readAt) >= 0) {
        for (int tile = 0; tile < 4; tile++)
            if (!digitalRead(sense[tile]))
                sample |= 1ULL << squareAt(tile, channel);
        scanning = false;
        if (++channel == 16) {
            if (sample != candidate) {
                candidate = sample;
                stable = 0;
            }
            if (stable < 4)
                stable++;
            if (stable == 4)
                occupancy = candidate;
            sample = 0;
            channel = 0;
        }
    }
}

bool number(const char *s, float &v, float lo, float hi) {
    char *end = nullptr;
    v = strtof(s, &end);
    return end != s && !*end && v >= lo && v <= hi;
}
bool saveCal(const Calibration &next) {
    if (!next.valid())
        return false;
    if (!storage || nv.putBytes("geometry", &next, sizeof next) != sizeof next) {
        report("ERR NVS");
        return true;
    }
    cal = next;
    report("OK CAL");
    return true;
}
bool parseCal(char **args) {
    Calibration next{};
    next.version = 1;
    for (int i = 0; i < 2; i++) {
        float sign;
        if (!number(args[i], next.steps[i], 10, 160) ||
            !number(args[i + 2], next.home[i], -300, -178) ||
            !number(args[i + 4], next.upper[i], 175, 300) || !number(args[i + 6], sign, -1, 1) ||
            fabsf(sign) != 1)
            return false;
        next.sign[i] = (int)sign;
    }
    return saveCal(next);
}
// Correct the steps/mm scale with a measured positive travel distance.
bool trim(char **args) {
    if (!cal.valid())
        return false;
    int i = !strcmp(args[0], "X") ? 0 : !strcmp(args[0], "Y") ? 1 : -1;
    float expected, measured;
    if (i < 0 || !number(args[1], expected, 10, 400) || !number(args[2], measured, 10, 400))
        return false;
    float ratio = expected / measured;
    if (ratio < 0.8f || ratio > 1.2f)
        return false;
    Calibration next = cal;
    next.steps[i] *= ratio;
    return saveCal(next);
}
void command(char *buf) {
    char *v[10], *save = nullptr;
    int n = 0;
    for (char *p = strtok_r(buf, " \t", &save); p; p = strtok_r(nullptr, " \t", &save)) {
        if (n == 10) {
            report("ERR ARGS");
            return;
        }
        v[n++] = p;
    }
    if (!n)
        return;
    auto is = [&](const char *name) { return strcmp(v[0], name) == 0; };
    if (is("STOP")) {
        shutdown("STOP");
        return;
    }
    if (is("DISARM")) {
        shutdown(nullptr);
        report("OK DISARM");
        return;
    }
    if (is("PING") && n == 1) {
        heartbeat = millis();
        report("PONG");
        return;
    }
    if (is("STATUS") && n == 1) {
        char s[120];
        snprintf(s, sizeof s,
                 "STATE %s ARM=%d HOME=%d BUSY=%d MAG=%d X=%ld Y=%ld LIM=%d%d ESTOP=%d CAL=%d",
                 fault ? fault : "OK", armed, referenced, phase != Idle, coil, (long)x, (long)y,
                 limitHit(0), limitHit(1), digitalRead(stopNCLoop), cal.valid());
        report(s);
        return;
    }
    if (is("SCAN") && n == 1) {
        if (stable < 4 || phase != Idle || coil) {
            report("ERR UNSTABLE");
            return;
        }
        char s[32];
        snprintf(s, sizeof s, "BOARD %08lX%08lX", (unsigned long)(occupancy >> 32),
                 (unsigned long)(occupancy & 0xffffffffULL));
        report(s);
        return;
    }
    if (is("MAG") && n == 2 && !strcmp(v[1], "0")) {
        magnetOff();
        report("OK OFF");
        return;
    }
    if (phase != Idle) {
        report("ERR BUSY");
        return;
    }
    if (is("RESET") && n == 1 && !armed) {
        opened = false;
        if (digitalRead(stopNCLoop) || opened) {
            report("ERR ESTOP");
            return;
        }
        fault = nullptr;
        report("OK RESET");
        return;
    }
    if (is("TRIM") && !armed) {
        if (n != 4 || !trim(v + 1))
            report("ERR TRIM");
        return;
    }
    if (is("CAL") && !armed) {
        if (n == 1) {
            char s[110];
            snprintf(s, sizeof s, "CAL %.5f %.5f %.3f %.3f %.3f %.3f %d %d", cal.steps[0],
                     cal.steps[1], cal.home[0], cal.home[1], cal.upper[0], cal.upper[1],
                     cal.sign[0], cal.sign[1]);
            report(s);
        } else if (n != 9 || !parseCal(v + 1))
            report("ERR CAL");
        return;
    }
    if (fault) {
        report("ERR LATCHED");
        return;
    }
    if (is("ARM") && n == 1 && !armed) {
        if (!cal.valid()) {
            report("ERR CAL");
            return;
        }
        heartbeat = activity = millis();
        armed = true;
        if (guard())
            report("OK ARM");
        return;
    }
    if ((is("LED") || is("DARK")) && !coil) {
        if (is("DARK") && n == 1)
            memset(leds.data, 0, sizeof leds.data);
        else if (is("LED") && n == 5) {
            float vals[4];
            for (int i = 0; i < 4; i++) {
                if (!number(v[i + 1], vals[i], 0, i ? 32 : 63) || truncf(vals[i]) != vals[i]) {
                    report("ERR LED");
                    return;
                }
            }
            for (int tile = 0; tile < 4; tile++)
                for (int c = 0; c < 16; c++) {
                    if (squareAt(tile, c) != (int)vals[0])
                        continue;
                    auto &p = leds.data[pixelAt(tile, c)];
                    p[0] = vals[2];
                    p[1] = vals[1];
                    p[2] = vals[3];
                }
        } else {
            report("ERR LED");
            return;
        }
        report(leds.show() ? "OK LED" : "ERR RMT");
        return;
    }
    if (!guard()) {
        report("ERR DISARMED");
        return;
    }
    if (is("HOME") && n == 1 && !coil) {
        referenced = false;
        axis = 0;
        homeStart = millis();
        digitalWrite(enableN, LOW);
        if (!guard())
            return;
        homePhase(limitHit(0) ? Release : Seek);
        report("ACK HOME");
        return;
    }
    if (!referenced) {
        report("ERR HOME");
        return;
    }
    if (is("MAG") && n == 2 && !strcmp(v[1], "1")) {
        if (!coil) {
            coilStart = activity = millis();
            coil = true;
            digitalWrite(magnet, HIGH);
        }
        if (!guard())
            return;
        report("OK ON");
        return;
    }
    if (is("MOVE") && n == 4) {
        float a, b, speed;
        if (!number(v[1], a, cal.home[0] + pullOff, cal.upper[0]) ||
            !number(v[2], b, cal.home[1] + pullOff, cal.upper[1]) || !number(v[3], speed, 1, 60)) {
            report("ERR RANGE");
            return;
        }
        activity = millis();
        report("ACK MOVE");
        moveTo(lroundf(a * cal.steps[0]), lroundf(b * cal.steps[1]), speed);
        return;
    }
    report("ERR COMMAND");
}
void receive() {
    static char buf[100];
    static size_t used = 0;
    static bool discard = false;
    static uint32_t frameStart;
    if (used && millis() - frameStart >= 500) {
        used = 0;
        discard = true;
        shutdown("FRAME_TIMEOUT");
    }
    for (int budget = 0; budget < 24 && Serial.available(); budget++) {
        int c = Serial.read();
        if (c == '!') {
            shutdown("STOP");
            used = 0;
            discard = true;
        } else if (c == '\n') {
            if (!discard) {
                buf[used] = 0;
                command(buf);
            }
            used = 0;
            discard = false;
            return;
        } else if (!discard && c != '\r') {
            if (used >= sizeof(buf) - 1 || c < 32 || c > 126) {
                discard = true;
                shutdown("BAD_FRAME");
            } else {
                if (!used)
                    frameStart = millis();
                buf[used++] = (char)c;
            }
        }
    }
}
} // namespace
void setup() {
    pinMode(magnet, OUTPUT);
    magnetOff();
#ifndef HOST_TEST
    REG_WRITE(GPIO_OUT_W1TS_REG, 1U << enableN); // preload disabled level
#endif
    pinMode(enableN, OUTPUT);
    digitalWrite(enableN, HIGH);
    for (int p : {stepA, stepB, dirA, dirB}) {
        pinMode(p, OUTPUT);
        digitalWrite(p, LOW);
    }
    pinMode(stopNCLoop, INPUT_PULLUP);
    attachInterrupt(digitalPinToInterrupt(stopNCLoop), stopEdge, RISING);
    for (int p : limit)
        pinMode(p, INPUT_PULLUP);
    for (int p : selectPin)
        pinMode(p, OUTPUT);
    for (int p : sense)
        pinMode(p, INPUT);
    Serial.begin(115200);
    storage = nv.begin("gambit", false);
    if (storage && nv.getBytesLength("geometry") == sizeof cal)
        nv.getBytes("geometry", &cal, sizeof cal);
    leds.begin();
    leds.show();
    report("READY GAMBIT 1");
    guard();
}
void loop() {
    guard();
    receive();
    if (guard()) {
        if (phase == Travel)
            travelTick();
        else if (phase != Idle)
            homeTick();
    }
    scanTick();
    if (!armed && !Serial.available())
        delay(1);
}
