#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestRepeatedSubarray {
public:
    int findLength(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<int> length(nums2.size() + 1);  // length[j + 1] belongs to nums2[j]
        int best = 0;
        for (int x : nums1) {
            for (int j = std::ssize(nums2) - 1; j >= 0; --j) {
                length[j + 1] = x == nums2[j] ? length[j] + 1 : 0;
                best = std::max(best, length[j + 1]);
            }
        }
        return best;
    }
};
