#pragma once

#include <algorithm>
#include <vector>

class TwoBestEvents {
public:
    int maxTwoEvents(const std::vector<std::vector<int>>& events) {
        int best = 0;
        for (const std::vector<int>& a : events) {
            best = std::max(best, a[2]);
            for (const std::vector<int>& b : events)
                if (a[1] < b[0]) best = std::max(best, a[2] + b[2]);
        }
        return best;
    }
};
