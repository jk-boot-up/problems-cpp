#pragma once

#include <algorithm>
#include <vector>

#include "my_hash_set.hpp"

class MaximumErasureValue {
public:
    int maximumUniqueSubarray(const std::vector<int>& nums) {
        MyHashSet<int> window;
        int sum = 0, best = 0, from = 0;
        for (int x : nums) {
            while (window.contains(x)) {
                window.erase(nums[from]);
                sum -= nums[from++];
            }
            window.insert(x);
            sum += x;
            best = std::max(best, sum);
        }
        return best;
    }
};
