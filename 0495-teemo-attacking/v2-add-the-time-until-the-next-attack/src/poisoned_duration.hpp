#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class PoisonedDuration {
public:
    int findPoisonedDuration(const std::vector<int>& timeSeries, int duration) {
        int total = duration;
        for (int i = 1; i < std::ssize(timeSeries); ++i) total += std::min(duration, timeSeries[i] - timeSeries[i - 1]);
        return total;
    }
};
