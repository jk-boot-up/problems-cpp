#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <numeric>
#include <vector>

class MinCostToEqualize {
public:
    long long minCost(const std::vector<int>& nums, const std::vector<int>& cost) {
        int lo = INT_MAX, hi = 0;
        for (int x : nums) {
            lo = std::min(lo, x);
            hi = std::max(hi, x);
        }
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (total(nums, cost, mid) > total(nums, cost, mid + 1)) lo = mid + 1;
            else hi = mid;
        }
        return total(nums, cost, lo);
    }

private:
    long long total(const std::vector<int>& nums, const std::vector<int>& cost, int target) {
        long long sum = 0;
        for (int i = 0; i < std::ssize(nums); ++i) sum += static_cast<long long>(std::abs(nums[i] - target)) * cost[i];
        return sum;
    }
};
