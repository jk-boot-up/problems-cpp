#pragma once

#include <algorithm>
#include <vector>

class MaximizeGreatness {
public:
    int maximizeGreatness(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int beaten = 0;
        for (int x : nums)
            if (x > nums[beaten]) ++beaten;
        return beaten;
    }
};
