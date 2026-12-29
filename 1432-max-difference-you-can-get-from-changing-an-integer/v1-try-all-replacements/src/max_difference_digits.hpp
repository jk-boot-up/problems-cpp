#pragma once

#include <algorithm>
#include <string>

#include "string_utils.hpp"

class MaxDifferenceDigits {
public:
    int maxDiff(int num) {
        std::string s = std::to_string(num);
        int high = num, low = num;
        for (char x = '0'; x <= '9'; ++x) {
            for (char y = '0'; y <= '9'; ++y) {
                std::string t = replaceAll(s, std::string(1, x), std::string(1, y));
                if (t[0] == '0') continue;
                high = std::max(high, std::stoi(t));
                low = std::min(low, std::stoi(t));
            }
        }
        return high - low;
    }
};
