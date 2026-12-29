#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class DistinctWindowSum {
public:
    long long maximumSubarraySum(const std::vector<int>& nums, int k) {
        long long best = 0;
        for (int from = 0; from + k <= std::ssize(nums); ++from) {
            MyHashSet<int> seen;
            long long sum = 0;
            for (int i = from; i < from + k; ++i) {
                seen.insert(nums[i]);
                sum += nums[i];
            }
            if (std::ssize(seen) == k) best = std::max(best, sum);
        }
        return best;
    }
};
