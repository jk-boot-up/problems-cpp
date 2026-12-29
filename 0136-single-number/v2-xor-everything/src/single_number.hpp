#pragma once

#include <vector>

class SingleNumber {
public:
    int singleNumber(const std::vector<int>& nums) {
        int x = 0;
        for (int v : nums) x ^= v;
        return x;
    }
};
