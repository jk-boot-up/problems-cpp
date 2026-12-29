#pragma once

#include <string>

class ClosestPalindrome {
public:
    std::string nearestPalindromic(const std::string& n) {
        long long number = std::stoll(n);
        for (long long distance = 1;; ++distance) {
            if (number >= distance && isPalindrome(number - distance)) return std::to_string(number - distance);
            if (isPalindrome(number + distance)) return std::to_string(number + distance);
        }
    }

private:
    bool isPalindrome(long long x) {
        long long reversed = 0;
        for (long long rest = x; rest > 0; rest /= 10) reversed = 10 * reversed + rest % 10;
        return reversed == x;
    }
};
