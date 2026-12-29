#pragma once

#include <string>

class ToHex {
public:
    std::string toHex(int num) {
        long long value = num < 0 ? num + (1LL << 32) : num;
        std::string out = "";
        do {
            int digit = static_cast<int>(value % 16);
            out = std::string(1, static_cast<char>(digit < 10 ? '0' + digit : 'a' + digit - 10)) + out;
            value /= 16;
        } while (value > 0);
        return out;
    }
};
