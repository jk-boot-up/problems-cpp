#pragma once

#include <stdexcept>
#include <vector>

class FairCandySwap {
public:
    std::vector<int> fairCandySwap(const std::vector<int>& aliceSizes, const std::vector<int>& bobSizes) {
        int difference = 0;
        for (int y : bobSizes) difference += y;
        for (int x : aliceSizes) difference -= x;
        for (int x : aliceSizes)
            for (int y : bobSizes)
                if (2 * (y - x) == difference) return {x, y};
        throw std::invalid_argument("no fair swap");
    }
};
