#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class HouseRobberFour {
public:
    int minCapability(const std::vector<int>& nums, int k) {
        int lo = 1, hi = 0;
        for (int x : nums) hi = std::max(hi, x);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi), houses = 0;
            for (int i = 0; i < std::ssize(nums); ++i) {
                if (nums[i] > mid) continue;
                ++houses;
                ++i;  // skip the neighbour
            }
            if (houses >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
