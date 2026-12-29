#pragma once

#include <string>

class AlternatingDigits {
public:
    int alternateDigitSum(int n) {
        int sum = 0, sign = 1;
        for (char c : std::to_string(n)) {
            sum += sign * (c - '0');
            sign = -sign;
        }
        return sum;
    }
};
