#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

class MinimumPartitionDifference {
public:
    int minimumDifference(const std::vector<int>& nums) {
        return choose(nums, 0, static_cast<int>(nums.size()) / 2, static_cast<int>(nums.size()) / 2, 0);
    }

private:
    int choose(const std::vector<int>& nums, int i, int plus, int minus, int diff) {
        if (i == std::ssize(nums)) return std::abs(diff);
        int best = INT_MAX;
        if (plus > 0) best = choose(nums, i + 1, plus - 1, minus, diff + nums[i]);
        if (minus > 0) best = std::min(best, choose(nums, i + 1, plus, minus - 1, diff - nums[i]));
        return best;
    }
};
