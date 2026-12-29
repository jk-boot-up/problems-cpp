#pragma once

#include <vector>

class FourSumII {
public:
    int fourSumCount(const std::vector<int>& nums1, const std::vector<int>& nums2, const std::vector<int>& nums3,
                     const std::vector<int>& nums4) {
        int count = 0;
        for (int a : nums1)
            for (int b : nums2)
                for (int c : nums3)
                    for (int d : nums4)
                        if (a + b + c + d == 0) ++count;
        return count;
    }
};
