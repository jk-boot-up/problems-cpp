#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class MinimumTimeDifference {
public:
    int findMinDifference(const std::vector<std::string>& timePoints) {
        int n = std::ssize(timePoints);
        std::vector<int> minutes(n);
        for (int i = 0; i < n; ++i) {
            std::vector<std::string> t = split(timePoints[i], ':');
            minutes[i] = 60 * std::stoi(t[0]) + std::stoi(t[1]);
        }
        std::sort(minutes.begin(), minutes.end());
        int best = minutes[0] + 1440 - minutes[n - 1];
        for (int i = 1; i < n; ++i) best = std::min(best, minutes[i] - minutes[i - 1]);
        return best;
    }
};
