#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxConsecutiveOnes {
public:
    int findMaxConsecutiveOnes(const std::vector<int>& nums) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int end = start;
            while (end < std::ssize(nums) && nums[end] == 1) ++end;
            best = std::max(best, end - start);
        }
        return best;
    }
};
