#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MinIncrementsOnSubarrays {
public:
    int minNumberOperations(const std::vector<int>& target) {
        int operations = target[0];
        for (int i = 1; i < std::ssize(target); ++i) operations += std::max(0, target[i] - target[i - 1]);
        return operations;
    }
};
