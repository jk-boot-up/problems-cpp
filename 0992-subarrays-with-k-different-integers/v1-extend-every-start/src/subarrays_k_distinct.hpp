#pragma once

#include <iterator>
#include <vector>

class SubarraysKDistinct {
public:
    int subarraysWithKDistinct(const std::vector<int>& nums, int k) {
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            std::vector<bool> seen(nums.size() + 1);
            int distinct = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                if (!seen[nums[j]]) {
                    seen[nums[j]] = true;
                    ++distinct;
                }
                if (distinct > k) break;
                if (distinct == k) ++total;
            }
        }
        return total;
    }
};
