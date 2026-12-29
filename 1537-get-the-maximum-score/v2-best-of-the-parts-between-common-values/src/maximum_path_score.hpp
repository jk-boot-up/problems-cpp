#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumPathScore {
public:
    int maxSum(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        long long a = 0, b = 0;
        int i = 0, j = 0;
        while (i < std::ssize(nums1) || j < std::ssize(nums2)) {
            if (j == std::ssize(nums2) || (i < std::ssize(nums1) && nums1[i] < nums2[j])) a += nums1[i++];
            else if (i == std::ssize(nums1) || nums2[j] < nums1[i]) b += nums2[j++];
            else {
                a = b = std::max(a, b) + nums1[i++];
                ++j;
            }
        }
        return static_cast<int>(std::max(a, b) % 1'000'000'007);
    }
};
