#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <numeric>
#include <vector>

class MedianOfTwoSortedArrays {
public:
    double findMedianSortedArrays(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<int> a = std::ssize(nums1) <= std::ssize(nums2) ? nums1 : nums2;
        std::vector<int> b = a == nums1 ? nums2 : nums1;
        int m = std::ssize(a), n = std::ssize(b), half = (m + n + 1) / 2, lo = 0, hi = m;
        while (true) {
            int i = std::midpoint(lo, hi), j = half - i;
            int aLeft = i == 0 ? INT_MIN : a[i - 1];
            int aRight = i == m ? INT_MAX : a[i];
            int bLeft = j == 0 ? INT_MIN : b[j - 1];
            int bRight = j == n ? INT_MAX : b[j];
            if (aLeft <= bRight && bLeft <= aRight) {
                int leftMax = std::max(aLeft, bLeft);
                if ((m + n) % 2 == 1) return leftMax;
                return (leftMax + static_cast<double>(std::min(aRight, bRight))) / 2;
            }
            if (aLeft > bRight) hi = i - 1;
            else lo = i + 1;
        }
    }
};
