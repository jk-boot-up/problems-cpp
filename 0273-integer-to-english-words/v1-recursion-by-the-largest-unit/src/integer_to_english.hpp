#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class IntegerToEnglish {
    inline static const std::vector<std::string> SMALL = {
        "",    "One",    "Two",    "Three",    "Four",     "Five",    "Six",     "Seven",     "Eight",    "Nine",
        "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
    inline static const std::vector<std::string> TENS = {"",      "",      "Twenty",  "Thirty", "Forty",
                                                         "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
    inline static const std::vector<int> VALUES = {1'000'000'000, 1'000'000, 1000, 100};
    inline static const std::vector<std::string> UNITS = {"Billion", "Million", "Thousand", "Hundred"};

public:
    std::string numberToWords(int num) { return num == 0 ? "Zero" : words(num); }

private:
    std::string words(int num) {
        for (int i = 0; i < std::ssize(VALUES); ++i)
            if (num >= VALUES[i]) return trim(words(num / VALUES[i]) + " " + UNITS[i] + " " + words(num % VALUES[i]));
        if (num < 20) return SMALL[num];
        return trim(TENS[num / 10] + " " + SMALL[num % 10]);
    }
};
