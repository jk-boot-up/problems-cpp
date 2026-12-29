#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MakeArrayContinuous {
public:
    int minOperations(std::vector<int> nums) {
        int n = std::ssize(nums), m = 1, keep = 0;
        std::sort(nums.begin(), nums.end());
        for (int i = 1; i < n; ++i)
            if (nums[i] != nums[i - 1]) nums[m++] = nums[i];
        for (int from = 0, to = 0; to < m; ++to) {
            while (nums[to] - nums[from] >= n) ++from;
            keep = std::max(keep, to - from + 1);
        }
        return n - keep;
    }
};
