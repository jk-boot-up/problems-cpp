#pragma once

#include <iterator>
#include <vector>

class MedianOfTwoSortedArrays {
public:
    double findMedianSortedArrays(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int total = std::ssize(nums1) + std::ssize(nums2), i = 0, j = 0, prev = 0, cur = 0;
        for (int k = 0; k <= total / 2; ++k) {
            prev = cur;
            if (j >= std::ssize(nums2) || (i < std::ssize(nums1) && nums1[i] <= nums2[j])) cur = nums1[i++];
            else cur = nums2[j++];
        }
        return total % 2 == 1 ? cur : (prev + static_cast<double>(cur)) / 2;
    }
};
