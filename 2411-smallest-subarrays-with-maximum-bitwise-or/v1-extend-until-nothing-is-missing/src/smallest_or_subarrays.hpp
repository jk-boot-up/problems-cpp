#pragma once

#include <iterator>
#include <vector>

class SmallestOrSubarrays {
public:
    std::vector<int> smallestSubarrays(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> suffix(n + 1);
        std::vector<int> out(n);
        for (int i = n - 1; i >= 0; --i) suffix[i] = suffix[i + 1] | nums[i];
        for (int i = 0; i < n; ++i) {
            int or_ = nums[i], end = i;
            while (or_ != suffix[i]) or_ |= nums[++end];
            out[i] = end - i + 1;
        }
        return out;
    }
};
