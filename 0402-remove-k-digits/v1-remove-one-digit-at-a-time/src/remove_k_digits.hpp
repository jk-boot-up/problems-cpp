#pragma once

#include <iterator>
#include <string>

class RemoveKDigits {
public:
    std::string removeKdigits(const std::string& num, int k) {
        std::string digits = num;
        for (int round = 0; round < k; ++round) {
            int i = 0;
            while (i + 1 < std::ssize(digits) && digits[i] <= digits[i + 1]) ++i;
            digits.erase(i, 1);
        }
        int zeros = 0;
        while (zeros < std::ssize(digits) - 1 && digits[zeros] == '0') ++zeros;
        return digits.empty() ? "0" : digits.substr(zeros);
    }
};
