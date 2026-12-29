#pragma once

#include <cstdlib>
#include <vector>

class StoneGameNine {
public:
    bool stoneGameIX(const std::vector<int>& stones) {
        std::vector<int> count(3);
        for (int s : stones) ++count[s % 3];
        if (count[0] % 2 == 0) return count[1] > 0 && count[2] > 0;
        return std::abs(count[1] - count[2]) > 2;
    }
};
