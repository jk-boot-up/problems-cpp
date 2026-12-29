#pragma once

#include <iterator>
#include <vector>

class CountFairPairs {
public:
    long long countFairPairs(const std::vector<int>& nums, int lower, int upper) {
        long long pairs = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = 0; j < i; ++j) {
                int sum = nums[i] + nums[j];
                if (lower <= sum && sum <= upper) ++pairs;
            }
        }
        return pairs;
    }
};
