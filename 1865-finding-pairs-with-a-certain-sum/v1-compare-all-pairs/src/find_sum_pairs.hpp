#pragma once

#include <vector>

class FindSumPairs {
    std::vector<int> nums1;
    std::vector<int> nums2;

public:
    FindSumPairs(const std::vector<int>& nums1, std::vector<int> nums2) : nums1(nums1), nums2(nums2) {}

    void add(int index, int val) { nums2[index] += val; }

    int count(int tot) {
        int pairs = 0;
        for (int x : nums1)
            for (int y : nums2)
                if (x + y == tot) ++pairs;
        return pairs;
    }
};
