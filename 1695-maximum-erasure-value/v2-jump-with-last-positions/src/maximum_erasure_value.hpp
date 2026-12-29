#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumErasureValue {
public:
    int maximumUniqueSubarray(const std::vector<int>& nums) {
        std::vector<int> prefix(nums.size() + 1);
        std::vector<int> after(10'001);
        int best = 0, from = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            prefix[i + 1] = prefix[i] + nums[i];
            from = std::max(from, after[nums[i]]);
            best = std::max(best, prefix[i + 1] - prefix[from]);
            after[nums[i]] = i + 1;
        }
        return best;
    }
};
