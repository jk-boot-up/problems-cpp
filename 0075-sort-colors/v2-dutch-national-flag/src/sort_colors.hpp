#pragma once

#include <iterator>
#include <utility>
#include <vector>

class SortColors {
public:
    void sortColors(std::vector<int>& nums) {
        int lo = 0, i = 0, hi = std::ssize(nums) - 1;
        while (i <= hi) {
            if (nums[i] == 0) swap(nums, lo++, i++);
            else if (nums[i] == 2) swap(nums, i, hi--);
            else ++i;
        }
    }

private:
    static void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
