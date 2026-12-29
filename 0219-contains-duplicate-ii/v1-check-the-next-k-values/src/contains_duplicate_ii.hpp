#pragma once

#include <iterator>
#include <vector>

class ContainsDuplicateII {
public:
    bool containsNearbyDuplicate(const std::vector<int>& nums, int k) {
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j <= i + k && j < std::ssize(nums); ++j) {
                if (nums[i] == nums[j]) return true;
            }
        }
        return false;
    }
};
