#pragma once

#include <algorithm>
#include <vector>

class HighestAltitude {
public:
    int largestAltitude(const std::vector<int>& gain) {
        int altitude = 0, best = 0;
        for (int g : gain) {
            altitude += g;
            best = std::max(best, altitude);
        }
        return best;
    }
};
