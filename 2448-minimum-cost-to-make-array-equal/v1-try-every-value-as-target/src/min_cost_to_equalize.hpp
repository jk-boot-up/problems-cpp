#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

class MinCostToEqualize {
public:
    long long minCost(const std::vector<int>& nums, const std::vector<int>& cost) {
        long long best = LLONG_MAX;
        for (int target : nums) {
            long long total = 0;
            for (int i = 0; i < std::ssize(nums); ++i)
                total += static_cast<long long>(std::abs(nums[i] - target)) * cost[i];
            best = std::min(best, total);
        }
        return best;
    }
};
