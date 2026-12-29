#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MaximumProductOfThree {
public:
    int maximumProduct(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = INT_MIN;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                for (int k = j + 1; k < n; ++k) best = std::max(best, nums[i] * nums[j] * nums[k]);
        return best;
    }
};
