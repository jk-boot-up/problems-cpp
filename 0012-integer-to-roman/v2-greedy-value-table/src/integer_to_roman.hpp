#pragma once

#include <iterator>
#include <string>
#include <vector>

class IntegerToRoman {
    inline static const std::vector<int> VALUES = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
    inline static const std::vector<std::string> SYMBOLS = {"M",  "CM", "D",  "CD", "C",  "XC", "L",
                                                            "XL", "X",  "IX", "V",  "IV", "I"};

public:
    std::string intToRoman(int num) {
        std::string sb;
        for (int i = 0; i < std::ssize(VALUES) && num > 0; ++i) {
            while (num >= VALUES[i]) {
                sb += SYMBOLS[i];
                num -= VALUES[i];
            }
        }
        return sb;
    }
};
