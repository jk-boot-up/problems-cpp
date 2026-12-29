#pragma once

#include <vector>

class NumberOfGoodPairs {
public:
    int numIdenticalPairs(const std::vector<int>& nums) {
        std::vector<int> seen(101);
        int pairs = 0;
        for (int x : nums) pairs += seen[x]++;
        return pairs;
    }
};
