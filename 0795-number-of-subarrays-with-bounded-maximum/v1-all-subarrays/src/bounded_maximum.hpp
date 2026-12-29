#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BoundedMaximum {
public:
    int numSubarrayBoundedMax(const std::vector<int>& nums, int left, int right) {
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int max = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                max = std::max(max, nums[j]);
                if (max > right) break;
                if (max >= left) ++total;
            }
        }
        return total;
    }
};
