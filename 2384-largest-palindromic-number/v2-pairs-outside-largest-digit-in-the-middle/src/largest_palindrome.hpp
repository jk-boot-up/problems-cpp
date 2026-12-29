#pragma once

#include <string>
#include <vector>

class LargestPalindrome {
public:
    std::string largestPalindromic(const std::string& num) {
        std::vector<int> count(10);
        for (char c : num) ++count[c - '0'];
        std::string left, middle;
        for (int d = 9; d >= 0; --d) {
            const char digit = static_cast<char>('0' + d);
            if (middle.empty() && count[d] % 2 == 1) middle = digit;
            if (d > 0 || !left.empty()) left.append(count[d] / 2, digit);
        }
        std::string result = left + middle + std::string(left.rbegin(), left.rend());
        return result.empty() ? "0" : result;
    }
};
