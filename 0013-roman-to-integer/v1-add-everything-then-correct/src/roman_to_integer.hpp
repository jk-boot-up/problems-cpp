#pragma once

#include <string>

class RomanToInteger {
public:
    int romanToInt(const std::string& s) {
        int sum = 0;
        for (char c : s) sum += value(c);
        auto contains = [&](const char* pair) { return s.find(pair) != std::string::npos; };
        if (contains("IV") || contains("IX")) sum -= 2;
        if (contains("XL") || contains("XC")) sum -= 20;
        if (contains("CD") || contains("CM")) sum -= 200;
        return sum;
    }

private:
    static int value(char c) {
        switch (c) {
            case 'I': return 1;
            case 'V': return 5;
            case 'X': return 10;
            case 'L': return 50;
            case 'C': return 100;
            case 'D': return 500;
            default: return 1000;
        }
    }
};
