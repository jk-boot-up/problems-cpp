#pragma once

#include <vector>

class NiceSubarrays {
public:
    int numberOfSubarrays(const std::vector<int>& nums, int k) {
        std::vector<int> seen(nums.size() + 1);
        seen[0] = 1;
        int odd = 0, total = 0;
        for (int x : nums) {
            odd += x % 2;
            if (odd >= k) total += seen[odd - k];
            ++seen[odd];
        }
        return total;
    }
};
