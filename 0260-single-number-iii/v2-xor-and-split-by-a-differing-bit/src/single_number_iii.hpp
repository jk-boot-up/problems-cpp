#pragma once

#include <vector>

class SingleNumberIII {
public:
    std::vector<int> singleNumber(const std::vector<int>& nums) {
        int x = 0;
        for (int v : nums) x ^= v;
        int bit = x & -x;
        int a = 0, b = 0;
        for (int v : nums) {
            if ((v & bit) != 0) a ^= v;
            else b ^= v;
        }
        return {a, b};
    }
};
