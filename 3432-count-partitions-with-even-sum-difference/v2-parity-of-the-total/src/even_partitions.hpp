#pragma once

#include <vector>

class EvenPartitions {
public:
    int countPartitions(const std::vector<int>& nums) {
        int total = 0;
        for (int x : nums) total += x;
        return total % 2 == 0 ? static_cast<int>(nums.size()) - 1 : 0;
    }
};
