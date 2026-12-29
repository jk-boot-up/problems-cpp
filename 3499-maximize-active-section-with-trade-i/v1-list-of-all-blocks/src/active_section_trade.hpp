#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class ActiveSectionTrade {
public:
    int maxActiveSectionsAfterTrade(const std::string& s) {
        std::vector<int> gaps;
        int zeros = 0, gain = 0;
        for (const std::string& part : split(s, '1')) {
            if (part.empty()) continue;
            gaps.push_back(static_cast<int>(part.size()));
            zeros += std::ssize(part);
        }
        for (int i = 1; i < std::ssize(gaps); ++i) gain = std::max(gain, gaps[i - 1] + gaps[i]);
        return std::ssize(s) - zeros + gain;
    }
};
