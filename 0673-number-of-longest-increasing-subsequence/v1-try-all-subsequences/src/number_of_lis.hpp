#pragma once

#include <iterator>
#include <vector>

class NumberOfLIS {
    int longest = 0;
    int count = 0;

public:
    int findNumberOfLIS(const std::vector<int>& nums) {
        longest = count = 0;
        for (int i = 0; i < std::ssize(nums); ++i) extend(nums, i, 1);
        return count;
    }

private:
    void extend(const std::vector<int>& nums, int last, int length) {
        if (length > longest) {
            longest = length;
            count = 0;
        }
        if (length == longest) ++count;
        for (int i = last + 1; i < std::ssize(nums); ++i)
            if (nums[i] > nums[last]) extend(nums, i, length + 1);
    }
};
