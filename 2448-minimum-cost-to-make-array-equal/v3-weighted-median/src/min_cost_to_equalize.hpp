#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class MinCostToEqualize {
public:
    long long minCost(const std::vector<int>& nums, const std::vector<int>& cost) {
        std::vector<int> order(nums.size());
        long long weight = 0, left = 0, total = 0;
        for (int i = 0; i < std::ssize(order); ++i) {
            order[i] = i;
            weight += cost[i];
        }
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return nums[a] < nums[b]; });
        int target = 0;
        for (int i : order) {
            left += cost[i];
            if (2 * left >= weight) {
                target = nums[i];
                break;
            }
        }
        for (int i = 0; i < std::ssize(nums); ++i)
            total += static_cast<long long>(std::abs(nums[i] - target)) * cost[i];
        return total;
    }
};
