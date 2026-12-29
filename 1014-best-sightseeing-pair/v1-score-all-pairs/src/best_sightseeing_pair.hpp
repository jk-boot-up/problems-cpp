#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BestSightseeingPair {
public:
    int maxScoreSightseeingPair(const std::vector<int>& values) {
        int best = 0;
        for (int i = 0; i < std::ssize(values); ++i)
            for (int j = i + 1; j < std::ssize(values); ++j) best = std::max(best, values[i] + values[j] + i - j);
        return best;
    }
};
