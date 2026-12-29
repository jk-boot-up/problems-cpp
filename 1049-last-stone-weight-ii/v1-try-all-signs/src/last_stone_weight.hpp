#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class LastStoneWeight {
public:
    int lastStoneWeightII(const std::vector<int>& stones) { return smallest(stones, 0, 0); }

private:
    int smallest(const std::vector<int>& stones, int i, int difference) {
        if (i == std::ssize(stones)) return difference;
        return std::min(smallest(stones, i + 1, difference + stones[i]),
                        smallest(stones, i + 1, std::abs(difference - stones[i])));
    }
};
