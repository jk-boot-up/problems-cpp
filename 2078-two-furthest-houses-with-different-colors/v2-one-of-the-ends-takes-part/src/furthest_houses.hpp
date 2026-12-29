#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class FurthestHouses {
public:
    int maxDistance(const std::vector<int>& colors) {
        int last = std::ssize(colors) - 1, best = 0;
        for (int i = 0; i <= last; ++i) {
            if (colors[i] != colors[0]) best = std::max(best, i);
            if (colors[i] != colors[last]) best = std::max(best, last - i);
        }
        return best;
    }
};
