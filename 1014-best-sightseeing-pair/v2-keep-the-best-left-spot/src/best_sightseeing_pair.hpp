#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BestSightseeingPair {
public:
    int maxScoreSightseeingPair(const std::vector<int>& values) {
        int left = values[0], best = 0;
        for (int j = 1; j < std::ssize(values); ++j) {
            best = std::max(best, left + values[j] - j);
            left = std::max(left, values[j] + j);
        }
        return best;
    }
};
