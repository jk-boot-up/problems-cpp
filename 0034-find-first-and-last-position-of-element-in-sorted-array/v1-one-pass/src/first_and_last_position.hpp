#pragma once

#include <iterator>
#include <vector>

class FirstAndLastPosition {
public:
    std::vector<int> searchRange(const std::vector<int>& nums, int target) {
        std::vector<int> range = {-1, -1};
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] != target) continue;
            if (range[0] < 0) range[0] = i;
            range[1] = i;
        }
        return range;
    }
};
