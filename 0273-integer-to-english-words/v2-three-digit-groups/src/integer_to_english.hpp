#pragma once

#include <string>
#include <vector>

#include "string_utils.hpp"

class IntegerToEnglish {
    inline static const std::vector<std::string> BELOW_20 = {
        "",    "One",    "Two",    "Three",    "Four",     "Five",    "Six",     "Seven",     "Eight",    "Nine",
        "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
    inline static const std::vector<std::string> TENS = {"",      "",      "Twenty",  "Thirty", "Forty",
                                                         "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
    inline static const std::vector<std::string> SCALES = {"", "Thousand", "Million", "Billion"};
    inline static const std::vector<int> DIVISORS = {1, 1'000, 1'000'000, 1'000'000'000};

public:
    std::string numberToWords(int num) {
        if (num == 0) return "Zero";
        std::vector<std::string> words;
        for (int g = 3; g >= 0; --g) {
            int chunk = num / DIVISORS[g] % 1000;
            if (chunk == 0) continue;
            spell(chunk, words);
            if (g > 0) words.push_back(SCALES[g]);
        }
        return join(words, " ");
    }

private:
    void spell(int n, std::vector<std::string>& words) {
        if (n >= 100) {
            words.push_back(BELOW_20[n / 100]);
            words.push_back("Hundred");
            n %= 100;
        }
        if (n >= 20) {
            words.push_back(TENS[n / 10]);
            n %= 10;
        }
        if (n > 0) words.push_back(BELOW_20[n]);
    }
};
