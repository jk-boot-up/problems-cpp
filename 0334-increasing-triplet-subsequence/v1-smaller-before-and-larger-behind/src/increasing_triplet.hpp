#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class IncreasingTriplet {
public:
    bool increasingTriplet(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> least = nums;
        std::vector<int> greatest = nums;
        for (int i = 1; i < n; ++i) least[i] = std::min(least[i - 1], nums[i]);
        for (int i = n - 2; i >= 0; --i) greatest[i] = std::max(greatest[i + 1], nums[i]);
        for (int i = 0; i < n; ++i)
            if (least[i] < nums[i] && nums[i] < greatest[i]) return true;
        return false;
    }
};
