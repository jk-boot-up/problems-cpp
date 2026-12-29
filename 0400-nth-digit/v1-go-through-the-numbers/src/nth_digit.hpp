#pragma once

#include <string>

class NthDigit {
public:
    int findNthDigit(int n) {
        int number = 1, digits = 1;
        for (long long limit = 10; n > digits; ++number) {
            n -= digits;
            if (number + 1 == limit) {
                limit *= 10;
                ++digits;
            }
        }
        return std::to_string(number)[n - 1] - '0';
    }
};
