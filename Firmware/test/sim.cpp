#include <cassert>
#include <fstream>
#include <sstream>
#include <iostream>
#define HOST_TEST
#include "../src/main.cpp"

uint64_t clockUs = 0;
int pins[40] = {};
int motorA = 0, motorB = 0;
int tripX = -40, tripY = -40;
bool stuck = false, missing = false;
unsigned tileBits[4] = {};
std::vector<uint64_t> pulses;
void digitalWrite(int p, int v) {
    if (p == 16 && !pins[p] && v) {
        motorA += pins[17] ? 1 : -1;
        pulses.push_back(clockUs);
    }
    if (p == 18 && !pins[p] && v)
        motorB += pins[19] ? 1 : -1;
    pins[p] = v;
}
int digitalRead(int p) {
    if (p == 32)
        return !stuck && (missing || (motorA + motorB) / 2 > tripX);
    if (p == 33)
        return (motorA - motorB) / 2 > tripY;
    for (int t = 0; t < 4; t++)
        if (p == sense[t])
            return !(tileBits[t] & (1u << (pins[25] + 2 * pins[26] + 4 * pins[27] + 8 * pins[14])));
    return pins[p];
}
void tick(int n = 1) {
    while (n--) {
        clockUs += 100;
        loop();
    }
}
void expect(std::string cmd, std::string want) {
    Serial.output.clear();
    Serial.input = cmd + "\n";
    while (Serial.available())
        tick();
    if (Serial.output.find(want) == std::string::npos) {
        std::cerr << cmd << " expected " << want << " got " << Serial.output;
        abort();
    }
}
void finish() {
    for (int i = 0; i < 1200000 && phase != Idle; i++) {
        if (millis() - heartbeat > 450)
            expect("PING", "PONG");
        tick();
    }
    assert(phase == Idle);
}
void safe() { assert(!coil && !pins[4] && pins[23] && !referenced && !armed); }
void home() {
    expect("RESET", "OK RESET");
    expect("ARM", "OK ARM");
    expect("HOME", "ACK HOME");
    finish();
    assert(referenced && !fault && !pins[23]);
    assert((motorA + motorB) / 2 == tripX + 120 && (motorA - motorB) / 2 == tripY + 120);
}
int main() {
    setup();
    safe();
    expect("ARM", "ERR CAL");
    expect("CAL nan 40 -221 -180 221 180 1 1", "ERR CAL");
    expect("CAL 40 40 -221 -180 221 180 1 1", "OK CAL");
    expect("TRIM X 100 50", "ERR TRIM");
    expect("TRIM Y 100 99", "OK CAL");
    assert(cal.steps[1] > 40.40 && cal.steps[1] < 40.41 && cal.steps[0] == 40);
    expect("CAL 40 40 -221 -180 221 180 1 1", "OK CAL");
    cal = {};
    setup();
    assert(cal.valid());
    expect("ARM", "OK ARM");
    expect("MAG 1", "ERR HOME");
    expect("DISARM", "OK DISARM");
    std::ifstream map("../Electronics/Squares.csv");
    std::string row;
    getline(map, row);
    uint64_t seen = 0;
    while (getline(map, row)) {
        std::istringstream in(row);
        std::string a[12];
        for (auto &s : a)
            getline(in, s, ',');
        int sq = a[0][0] - 'a' + 8 * (a[0][1] - '1'), t = a[1][0] - 'A';
        assert(sense[t] == stoi(a[4]));
        tileBits[t] = 1u << stoi(a[5]);
        tick(200);
        assert(occupancy == (1ULL << sq));
        seen |= occupancy;
        expect("DARK", "OK LED");
        expect("LED " + std::to_string(sq) + " 5 7 9", "OK LED");
        auto pixel = leds.data[stoi(a[9])];
        assert(pixel[0] == 7 && pixel[1] == 5 && pixel[2] == 9);
        tileBits[t] = 0;
    }
    assert(seen == UINT64_MAX);
    tick(200);
    expect("SCAN", "BOARD 0000000000000000");
    expect("LED 1 255 0 0", "ERR LED");
    tileBits[0] = 1;
    tick(48);
    assert(stable < 4 && !occupancy);
    tileBits[0] = 0;
    tick(200);
    expect("SCAN", "BOARD 0000000000000000");
    for (auto &bits : tileBits)
        bits = 0xffff;
    tick(200);
    expect("SCAN", "BOARD FFFFFFFFFFFFFFFF");
    for (auto &bits : tileBits)
        bits = 0;
    std::cout << "PASS debounce and full occupancy mask\n";
    std::cout << "PASS calibration persistence, all 64 Hall inputs and LED positions\n";
    clockUs = UINT32_MAX - 2000ULL;
    home();
    assert(x == -218 * 40 && y == -177 * 40);
    int a = motorA, b = motorB;
    pulses.clear();
    expect("MOVE 222 0 20", "ERR RANGE");
    expect("MOVE -168 -177 40", "ACK MOVE");
    expect("MOVE 0 0 1", "ERR BUSY");
    finish();
    assert(motorA - a == 2000 && motorB - b == 2000);
    auto dt = [](int i) { return pulses[i] - pulses[i - 1]; };
    assert(dt(1) > dt(1000) && dt(1999) > dt(1000));
    std::cout << "PASS homing and timer rollover, X +50 mm A=2000 B=2000, ramp intervals (us) "
              << dt(1) << " " << dt(1000) << " " << dt(1999) << "\n";
    a = motorA;
    b = motorB;
    expect("MOVE -118 -127 40", "ACK MOVE");
    finish();
    assert(motorA - a == 4000 && motorB - b == 0);
    std::cout << "PASS diagonal +50,+50 mm A=4000 B=0\n";
    // Exercise unequal pulse counts, reversed motion and a zero-length segment.
    a = motorA;
    b = motorB;
    expect("MOVE -130.25 -121.75 20", "ACK MOVE");
    finish();
    assert(motorA - a == -280 && motorB - b == -700);
    a = motorA;
    b = motorB;
    expect("MOVE -130.25 -121.75 20", "DONE MOVE");
    assert(motorA == a && motorB == b);
    expect("MOVE nan 0 20", "ERR RANGE");
    expect("MOVE 1 2 61", "ERR RANGE");
    expect("MOVE 0 -178 15", "ERR RANGE");
    std::cout << "PASS unequal reverse pulse counts, zero-length move, malformed coordinates and "
                 "soft limits\n";
    expect("MAG 1", "OK ON");
    assert(pins[4]);
    expect("SCAN", "ERR UNSTABLE");
    expect("MOVE 0 0 10", "ACK MOVE");
    clockUs += 1500000;
    tick();
    safe();
    assert(!strcmp(fault, "TIMEOUT"));
    tripX = (motorA + motorB) / 2 - 40;
    tripY = (motorA - motorB) / 2 - 40;
    home();
    expect("MAG 1", "OK ON");
    for (int i = 0; i < 7; i++) {
        clockUs += 500000;
        expect("PING", "PONG");
    }
    expect("MAG 1", "OK ON");
    clockUs += 500000;
    tick();
    safe();
    assert(!strcmp(fault, "MAG_TIMEOUT"));
    home();
    expect("MAG 1", "OK ON");
    stopEdge();
    assert(!pins[4] && pins[23]);
    tick();
    safe();
    assert(!strcmp(fault, "ESTOP"));
    pins[21] = 1;
    expect("RESET", "ERR ESTOP");
    pins[21] = 0;
    home();
    expect("MAG 1", "OK ON");
    expect("!", "FAULT STOP");
    safe();
    home();
    expect("MOVE 0 0 20", "ACK MOVE");
    stuck = true;
    tick();
    safe();
    assert(!strcmp(fault, "LIMIT"));
    expect("RESET", "OK RESET");
    expect("ARM", "OK ARM");
    expect("HOME", "ACK");
    finish();
    safe();
    assert(!strcmp(fault, "SWITCH_STUCK"));
    stuck = false;
    missing = true;
    expect("RESET", "OK RESET");
    expect("ARM", "OK ARM");
    expect("HOME", "ACK");
    finish();
    safe();
    assert(!strcmp(fault, "SWITCH_MISSING"));
    Serial.input = "MAG ";
    tick();
    clockUs += 500000;
    tick();
    expect("1", "");
    safe();
    expect("RESET", "OK RESET");
    Serial.input = "AR";
    tick();
    clockUs += 500000;
    tick();
    assert(!strcmp(fault, "FRAME_TIMEOUT"));
    expect("M", "");
    safe();
    expect("RESET", "OK RESET");
    expect("ARM", "OK ARM");
    for (int i = 0; i < 61; i++) {
        clockUs += 500000;
        expect("PING", "PONG");
    }
    safe();
    assert(!strcmp(fault, "IDLE"));
    expect("RESET", "OK RESET");
    expect("ARM", "OK ARM");
    expect(std::string(105, 'A'), "FAULT BAD_FRAME");
    safe();
    std::cout << "PASS travel limits, stuck/missing switches, serial and physical stop, link and "
                 "magnet deadlines\n";
}
