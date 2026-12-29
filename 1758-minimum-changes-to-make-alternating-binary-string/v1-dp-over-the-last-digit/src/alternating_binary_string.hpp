#pragma once

#include <algorithm>
#include <string>

class AlternatingBinaryString {
public:
    int minOperations(const std::string& s) {
        int zero = 0, one = 0;
        for (char c : s) {
            int nextZero = one + (c == '0' ? 0 : 1), nextOne = zero + (c == '1' ? 0 : 1);
            zero = nextZero;
            one = nextOne;
        }
        return std::min(zero, one);
    }
};
