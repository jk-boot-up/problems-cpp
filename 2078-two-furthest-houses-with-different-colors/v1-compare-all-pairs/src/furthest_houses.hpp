#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class FurthestHouses {
public:
    int maxDistance(const std::vector<int>& colors) {
        int best = 0;
        for (int i = 0; i < std::ssize(colors); ++i)
            for (int j = i + 1; j < std::ssize(colors); ++j)
                if (colors[i] != colors[j]) best = std::max(best, j - i);
        return best;
    }
};
