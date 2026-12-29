#pragma once

#include <vector>

class SingleElementSorted {
public:
    int singleNonDuplicate(const std::vector<int>& nums) {
        int x = 0;
        for (int v : nums) x ^= v;
        return x;
    }
};
