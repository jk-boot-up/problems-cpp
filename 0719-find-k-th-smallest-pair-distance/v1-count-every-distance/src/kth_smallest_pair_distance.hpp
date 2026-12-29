#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class KthSmallestPairDistance {
public:
    int smallestDistancePair(const std::vector<int>& nums, int k) {
        int max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> count(max + 1);
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = 0; j < i; ++j) ++count[std::abs(nums[i] - nums[j])];
        int distance = 0;
        while (k > count[distance]) k -= count[distance++];
        return distance;
    }
};
