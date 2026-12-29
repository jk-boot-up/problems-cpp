#pragma once

#include <algorithm>
#include <vector>

class MergeSortedArray {
public:
    void merge(std::vector<int>& nums1, int m, const std::vector<int>& nums2, int n) {
        std::copy_n(nums2.begin(), n, nums1.begin() + m);
        std::sort(nums1.begin(), nums1.end());
    }
};
