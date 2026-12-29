#pragma once

#include <iterator>
#include <vector>

class CountRangeSums {
public:
    int countRangeSum(const std::vector<int>& nums, int lower, int upper) {
        int count = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                if (sum >= lower && sum <= upper) ++count;
            }
        }
        return count;
    }
};
