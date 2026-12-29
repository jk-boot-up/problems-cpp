#pragma once

#include <iterator>
#include <vector>

class EqualDivisiblePairs {
public:
    int countPairs(const std::vector<int>& nums, int k) {
        int pairs = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[i] == nums[j] && i * j % k == 0) ++pairs;
        return pairs;
    }
};
