#pragma once

#include <iterator>
#include <utility>
#include <vector>

class NextPermutation {
public:
    void nextPermutation(std::vector<int>& nums) {
        int i = std::ssize(nums) - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) --i;
        if (i >= 0) {
            int j = std::ssize(nums) - 1;
            while (nums[j] <= nums[i]) --j;
            swap(nums, i, j);
        }
        for (int l = i + 1, r = std::ssize(nums) - 1; l < r; ++l, --r) swap(nums, l, r);
    }

private:
    static void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
