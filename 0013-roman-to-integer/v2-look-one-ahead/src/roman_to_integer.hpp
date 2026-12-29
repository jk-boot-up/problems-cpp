#pragma once

#include <iterator>
#include <stdexcept>
#include <string>

class RomanToInteger {
    static int value(char c) {
        switch (c) {
            case 'I': return 1;
            case 'V': return 5;
            case 'X': return 10;
            case 'L': return 50;
            case 'C': return 100;
            case 'D': return 500;
            case 'M': return 1000;
            default: throw std::invalid_argument(std::string("Not a Roman symbol: ") + c);
        }
    }

public:
    int romanToInt(const std::string& s) {
        int total = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            int v = value(s[i]);
            if (i + 1 < std::ssize(s) && v < value(s[i + 1])) {
                total -= v;
            } else {
                total += v;
            }
        }
        return total;
    }
};
