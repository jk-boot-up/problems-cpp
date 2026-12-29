#pragma once

#include <algorithm>
#include <iterator>
#include <string>

#include "string_utils.hpp"

class LargestGoodInteger {
public:
    std::string largestGoodInteger(const std::string& num) {
        int best = -1;
        for (int i = 2; i < std::ssize(num); ++i) {
            char c = num[i];
            if (c == num[i - 1] && c == num[i - 2]) best = std::max(best, c - '0');
        }
        return best < 0 ? "" : repeat(std::to_string(best), 3);
    }
};
