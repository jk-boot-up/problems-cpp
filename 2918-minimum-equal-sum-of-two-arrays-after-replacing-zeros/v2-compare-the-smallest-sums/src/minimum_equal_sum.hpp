#pragma once

#include <algorithm>
#include <vector>

class MinimumEqualSum {
public:
    long long minSum(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        long long a = smallest(nums1), b = smallest(nums2);
        if ((a < b && !hasZero(nums1)) || (b < a && !hasZero(nums2))) return -1;
        return std::max(a, b);
    }

private:
    long long smallest(const std::vector<int>& nums) {
        long long sum = 0;
        for (int x : nums) sum += std::max(x, 1);
        return sum;
    }

    bool hasZero(const std::vector<int>& nums) {
        for (int x : nums)
            if (x == 0) return true;
        return false;
    }
};
