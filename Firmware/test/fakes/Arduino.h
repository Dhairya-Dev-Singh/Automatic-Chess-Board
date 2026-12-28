#pragma once
#include <cstdint>
#include <cstdio>
#include <string>
#include <vector>
#define IRAM_ATTR
enum { LOW = 0, HIGH = 1, INPUT, OUTPUT, INPUT_PULLUP, RISING };
extern uint64_t clockUs;
extern int pins[40];
inline uint32_t micros() { return clockUs; }
inline uint32_t millis() { return clockUs / 1000; }
inline void delay(int n) { clockUs += n * 1000; }
inline void delayMicroseconds(int n) { clockUs += n; }
inline void pinMode(int, int) {}
inline int digitalPinToInterrupt(int n) { return n; }
inline void attachInterrupt(int, void (*)(), int) {}
void digitalWrite(int, int);
int digitalRead(int);
struct FakeSerial {
    std::string input, output;
    void begin(int) {}
    int availableForWrite() { return 128; }
    void println(const char *s) {
        output += s;
        output += '\n';
    }
    int available() { return input.size(); }
    int read() {
        int c = input.front();
        input.erase(0, 1);
        return c;
    }
} Serial;
