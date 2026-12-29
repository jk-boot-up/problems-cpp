#pragma once

#include <string>

#include "string_utils.hpp"

class LargestGoodInteger {
public:
    std::string largestGoodInteger(const std::string& num) {
        for (int d = 9; d >= 0; --d) {
            std::string good = repeat(std::to_string(d), 3);
            if (num.find(good) != std::string::npos) return good;
        }
        return "";
    }
};
