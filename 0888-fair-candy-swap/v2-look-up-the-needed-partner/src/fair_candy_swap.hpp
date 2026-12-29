#pragma once

#include <stdexcept>
#include <vector>

#include "my_hash_set.hpp"

class FairCandySwap {
public:
    std::vector<int> fairCandySwap(const std::vector<int>& aliceSizes, const std::vector<int>& bobSizes) {
        int difference = 0;
        MyHashSet<int> bob;
        for (int y : bobSizes) {
            difference += y;
            bob.insert(y);
        }
        for (int x : aliceSizes) difference -= x;
        for (int x : aliceSizes)
            if (bob.contains(x + difference / 2)) return {x, x + difference / 2};
        throw std::invalid_argument("no fair swap");
    }
};
