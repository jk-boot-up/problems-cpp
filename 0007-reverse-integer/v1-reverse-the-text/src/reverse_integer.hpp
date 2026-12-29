#pragma once

#include <climits>
#include <cstdlib>
#include <string>

class ReverseInteger {
public:
    int reverse(int x) {
        std::string digits = std::to_string(std::abs(static_cast<long long>(x)));
        long long value = std::stoll(std::string(digits.rbegin(), digits.rend()));
        if (x < 0) value = -value;
        return value < INT_MIN || value > INT_MAX ? 0 : static_cast<int>(value);
    }
};
