#pragma once

#include <algorithm>
#include <vector>

class MakeArrayIncreasing {
public:
    int minOperations(const std::vector<int>& nums) {
        int operations = 0, last = 0;
        for (int x : nums) {
            last = std::max(x, last + 1);
            operations += last - x;
        }
        return operations;
    }
};
