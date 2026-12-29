#pragma once

#include <algorithm>
#include <string>
#include <vector>

class MinimumTimeDifference {
public:
    int findMinDifference(const std::vector<std::string>& timePoints) {
        std::vector<bool> marked(1440);
        for (const std::string& t : timePoints) {
            int minute = 60 * std::stoi(t.substr(0, 2)) + std::stoi(t.substr(3));
            if (marked[minute]) return 0;
            marked[minute] = true;
        }
        int first = -1, last = -1, best = 1440;
        for (int minute = 0; minute < 1440; ++minute) {
            if (!marked[minute]) continue;
            if (first < 0) first = minute;
            else best = std::min(best, minute - last);
            last = minute;
        }
        return std::min(best, first + 1440 - last);
    }
};
