#pragma once

#include <string>

class NthDigit {
public:
    int findNthDigit(int n) {
        long long rest = n, first = 1;
        int digits = 1;
        while (rest > 9 * first * digits) {
            rest -= 9 * first * digits;
            first *= 10;
            ++digits;
        }
        long long number = first + (rest - 1) / digits;
        return std::to_string(number)[static_cast<int>((rest - 1) % digits)] - '0';
    }
};
