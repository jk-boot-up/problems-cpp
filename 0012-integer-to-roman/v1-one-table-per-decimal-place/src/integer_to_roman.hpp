#pragma once

#include <string>
#include <vector>

class IntegerToRoman {
    inline static const std::vector<std::string> THOUSANDS = {"", "M", "MM", "MMM"};
    inline static const std::vector<std::string> HUNDREDS = {"",  "C",  "CC",  "CCC",  "CD",
                                                             "D", "DC", "DCC", "DCCC", "CM"};
    inline static const std::vector<std::string> TENS = {"", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"};
    inline static const std::vector<std::string> ONES = {"", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"};

public:
    std::string intToRoman(int num) {
        return THOUSANDS[num / 1000] + HUNDREDS[num / 100 % 10] + TENS[num / 10 % 10] + ONES[num % 10];
    }
};
