#pragma once

#include <iterator>
#include <vector>

class ReversePairs {
public:
    int reversePairs(const std::vector<int>& nums) {
        int pairs = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[i] > 2LL * nums[j]) ++pairs;
        return pairs;
    }
};
