#pragma once

#include <iterator>
#include <vector>

class IntersectionOfTwoArraysII {
public:
    std::vector<int> intersect(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<bool> used(nums2.size());
        std::vector<int> out;
        for (int x : nums1) {
            for (int j = 0; j < std::ssize(nums2); ++j) {
                if (used[j] || nums2[j] != x) continue;
                used[j] = true;
                out.push_back(x);
                break;
            }
        }
        return out;
    }
};
