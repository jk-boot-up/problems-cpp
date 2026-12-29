#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumProductSubarray {
public:
    int maxProduct(const std::vector<int>& nums) {
        int best = nums[0];
        for (int start = 0; start < std::ssize(nums); ++start) {
            int product = 1;
            for (int end = start; end < std::ssize(nums); ++end) {
                product *= nums[end];
                best = std::max(best, product);
            }
        }
        return best;
    }
};
