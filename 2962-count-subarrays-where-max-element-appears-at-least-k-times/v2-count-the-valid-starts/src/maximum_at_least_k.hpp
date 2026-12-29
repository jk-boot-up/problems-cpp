#pragma once

#include <algorithm>
#include <vector>

class MaximumAtLeastK {
public:
    long long countSubarrays(const std::vector<int>& nums, int k) {
        int max = 0, inside = 0, from = 0;
        for (int x : nums) max = std::max(max, x);
        long long total = 0;
        for (int x : nums) {
            if (x == max) ++inside;
            while (inside == k)
                if (nums[from++] == max) --inside;
            total += from;
        }
        return total;
    }
};
