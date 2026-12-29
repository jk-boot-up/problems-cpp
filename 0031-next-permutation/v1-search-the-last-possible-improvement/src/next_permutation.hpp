#pragma once

#include <algorithm>
#include <iterator>
#include <utility>
#include <vector>

class NextPermutation {
public:
    void nextPermutation(std::vector<int>& nums) {
        for (int i = std::ssize(nums) - 2; i >= 0; --i) {
            int best = -1;
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[j] > nums[i] && (best < 0 || nums[j] < nums[best])) best = j;
            if (best < 0) continue;
            std::swap(nums[i], nums[best]);
            std::sort(nums.begin() + i + 1, nums.end());
            return;
        }
        std::sort(nums.begin(), nums.end());
    }
};
