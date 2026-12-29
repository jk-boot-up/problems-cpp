#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SwapsForIncreasing {
public:
    int minSwap(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int keep = 0, swap = 1, n = std::ssize(nums1);
        for (int i = 1; i < n; ++i) {
            int nextKeep = n, nextSwap = n;
            if (nums1[i] > nums1[i - 1] && nums2[i] > nums2[i - 1]) {
                nextKeep = keep;
                nextSwap = swap + 1;
            }
            if (nums1[i] > nums2[i - 1] && nums2[i] > nums1[i - 1]) {
                nextKeep = std::min(nextKeep, swap);
                nextSwap = std::min(nextSwap, keep + 1);
            }
            keep = nextKeep;
            swap = nextSwap;
        }
        return std::min(keep, swap);
    }
};
