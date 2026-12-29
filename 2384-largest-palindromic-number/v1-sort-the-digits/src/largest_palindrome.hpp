#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class LargestPalindrome {
public:
    std::string largestPalindromic(const std::string& num) {
        std::string digits = num;
        std::sort(digits.begin(), digits.end());
        std::string left, middle;
        for (int i = std::ssize(digits) - 1; i >= 0; --i) {
            if (i > 0 && digits[i] == digits[i - 1]) {
                if (digits[i] != '0' || !left.empty()) left += digits[i];
                --i;
            } else if (middle.empty()) {
                middle = digits[i];
            }
        }
        std::string result = left + middle + std::string(left.rbegin(), left.rend());
        return result.empty() ? "0" : result;
    }
};
