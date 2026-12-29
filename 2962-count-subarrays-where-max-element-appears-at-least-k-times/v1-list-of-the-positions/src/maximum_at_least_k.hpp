#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumAtLeastK {
public:
    long long countSubarrays(const std::vector<int>& nums, int k) {
        int max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> positions;
        long long total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] == max) positions.push_back(i);
            if (std::ssize(positions) >= k) total += positions[std::ssize(positions) - k] + 1;
        }
        return total;
    }
};
