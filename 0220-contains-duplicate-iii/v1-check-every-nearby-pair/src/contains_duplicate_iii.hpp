#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class ContainsDuplicateIII {
public:
    bool containsNearbyAlmostDuplicate(const std::vector<int>& nums, int indexDiff, int valueDiff) {
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums) && j - i <= indexDiff; ++j)
                if (std::abs(static_cast<long long>(nums[i]) - nums[j]) <= valueDiff) return true;
        return false;
    }
};
