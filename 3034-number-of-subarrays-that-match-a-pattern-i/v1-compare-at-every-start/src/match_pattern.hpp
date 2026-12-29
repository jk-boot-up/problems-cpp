#pragma once

#include <iterator>
#include <vector>

class MatchPattern {
public:
    int countMatchingSubarrays(const std::vector<int>& nums, const std::vector<int>& pattern) {
        int count = 0;
        for (int i = 0; i + std::ssize(pattern) < std::ssize(nums); ++i) {
            int k = 0;
            while (k < std::ssize(pattern) &&
                   ((nums[i + k + 1] > nums[i + k]) - (nums[i + k + 1] < nums[i + k])) == pattern[k])
                ++k;
            if (k == std::ssize(pattern)) ++count;
        }
        return count;
    }
};
