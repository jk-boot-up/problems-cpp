#pragma once

#include <string>

#include "string_utils.hpp"

class MaxDifferenceDigits {
public:
    int maxDiff(int num) {
        std::string s = std::to_string(num);
        std::string high = s;
        std::string low = s;
        for (char c : s) {
            if (c == '9') continue;
            high = replaceAll(s, std::string(1, c), std::string(1, '9'));
            break;
        }
        if (s[0] != '1') low = replaceAll(s, std::string(1, s[0]), std::string(1, '1'));
        else
            for (char c : s) {
                if (c <= '1') continue;
                low = replaceAll(s, std::string(1, c), std::string(1, '0'));
                break;
            }
        return std::stoi(high) - std::stoi(low);
    }
};
