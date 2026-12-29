#pragma once

#include <iterator>
#include <vector>

class NextGreaterElementI {
public:
    std::vector<int> nextGreaterElement(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<int> out(nums1.size());
        for (int i = 0; i < std::ssize(nums1); ++i) {
            int j = 0;
            while (nums2[j] != nums1[i]) ++j;
            while (j < std::ssize(nums2) && nums2[j] <= nums1[i]) ++j;
            out[i] = j < std::ssize(nums2) ? nums2[j] : -1;
        }
        return out;
    }
};
