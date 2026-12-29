#pragma once

#include <algorithm>
#include <vector>

class PoisonedDuration {
public:
    int findPoisonedDuration(const std::vector<int>& timeSeries, int duration) {
        int total = 0, end = 0;
        for (int t : timeSeries) {
            total += t + duration - std::max(end, t);
            end = t + duration;
        }
        return total;
    }
};
