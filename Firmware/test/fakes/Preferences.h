#pragma once
#include <cstring>
struct Preferences {
    unsigned char saved[100]{};
    size_t len = 0;
    bool begin(const char *, bool) { return true; }
    size_t getBytesLength(const char *) { return len; }
    size_t putBytes(const char *, const void *p, size_t n) {
        memcpy(saved, p, n);
        return len = n;
    }
    size_t getBytes(const char *, void *p, size_t n) {
        memcpy(p, saved, n);
        return n;
    }
};
