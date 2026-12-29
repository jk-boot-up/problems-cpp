#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class MinSumSquaredDifference {
public:
    long long minSumSquareDiff(const std::vector<int>& nums1, const std::vector<int>& nums2, int k1, int k2) {
        long long steps = static_cast<long long>(k1) + k2, sum = 0;
        std::vector<long long> count(100'001);
        for (int i = 0; i < std::ssize(nums1); ++i) ++count[std::abs(nums1[i] - nums2[i])];
        for (int d = 100'000; d > 0; --d) {
            long long lowered = std::min(steps, count[d]);
            steps -= lowered;
            count[d - 1] += lowered;
            sum += (count[d] - lowered) * d * d;
        }
        return sum;
    }
};
