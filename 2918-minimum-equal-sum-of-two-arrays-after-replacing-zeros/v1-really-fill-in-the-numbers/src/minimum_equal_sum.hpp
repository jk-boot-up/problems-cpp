#pragma once

#include <cstdlib>
#include <iterator>
#include <numeric>
#include <vector>

class MinimumEqualSum {
public:
    long long minSum(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<long long> a = fill(nums1);
        std::vector<long long> b = fill(nums2);
        long long sumA = std::accumulate(a.begin(), a.end(), 0LL), sumB = std::accumulate(b.begin(), b.end(), 0LL);
        std::vector<int> nums = sumA < sumB ? nums1 : nums2;
        std::vector<long long> smaller = sumA < sumB ? a : b;
        long long missing = std::abs(sumA - sumB);
        int zero = std::ssize(nums) - 1;
        while (zero >= 0 && nums[zero] != 0) --zero;
        if (missing > 0 && zero < 0) return -1;
        if (missing > 0) smaller[zero] += missing;
        return std::accumulate(smaller.begin(), smaller.end(), 0LL);
    }

private:
    std::vector<long long> fill(const std::vector<int>& nums) {
        std::vector<long long> filled(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) filled[i] = nums[i] == 0 ? 1 : nums[i];
        return filled;
    }
};
