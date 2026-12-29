#pragma once

#include <vector>

class BoundedMaximum {
public:
    int numSubarrayBoundedMax(const std::vector<int>& nums, int left, int right) {
        return atMost(nums, right) - atMost(nums, left - 1);
    }

private:
    int atMost(const std::vector<int>& nums, int limit) {
        int total = 0, run = 0;
        for (int x : nums) {
            run = x <= limit ? run + 1 : 0;
            total += run;
        }
        return total;
    }
};
