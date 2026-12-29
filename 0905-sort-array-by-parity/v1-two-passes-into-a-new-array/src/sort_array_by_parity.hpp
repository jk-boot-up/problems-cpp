#pragma once

#include <vector>

class SortArrayByParity {
public:
    std::vector<int> sortArrayByParity(const std::vector<int>& nums) {
        std::vector<int> out(nums.size());
        int k = 0;
        for (int parity = 0; parity < 2; ++parity)
            for (int x : nums)
                if (x % 2 == parity) out[k++] = x;
        return out;
    }
};
