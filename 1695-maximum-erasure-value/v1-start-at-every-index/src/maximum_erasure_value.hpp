#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class MaximumErasureValue {
public:
    int maximumUniqueSubarray(const std::vector<int>& nums) {
        int best = 0;
        for (int from = 0; from < std::ssize(nums); ++from) {
            MyHashSet<int> seen;
            int sum = 0;
            for (int i = from; i < std::ssize(nums) && !seen.contains(nums[i]); ++i) {
                seen.insert(nums[i]);
                sum += nums[i];
            }
            best = std::max(best, sum);
        }
        return best;
    }
};
