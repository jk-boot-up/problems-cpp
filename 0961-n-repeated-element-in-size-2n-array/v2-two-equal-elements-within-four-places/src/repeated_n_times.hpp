#pragma once

#include <algorithm>
#include <vector>

class RepeatedNTimes {
public:
    int repeatedNTimes(const std::vector<int>& nums) {
        for (int i = 1;; ++i)
            for (int j = std::max(0, i - 3); j < i; ++j)
                if (nums[i] == nums[j]) return nums[i];
    }
};
