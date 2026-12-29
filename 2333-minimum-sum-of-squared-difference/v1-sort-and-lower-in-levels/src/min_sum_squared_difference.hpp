#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class MinSumSquaredDifference {
public:
    long long minSumSquareDiff(const std::vector<int>& nums1, const std::vector<int>& nums2, int k1, int k2) {
        int n = std::ssize(nums1);
        std::vector<int> d(n);
        for (int i = 0; i < n; ++i) d[i] = std::abs(nums1[i] - nums2[i]);
        std::sort(d.begin(), d.end());
        long long steps = static_cast<long long>(k1) + k2, sum = 0;
        int i = n - 1;
        long long height = d[i];
        while (height > 0) {
            while (i > 0 && d[i - 1] >= height) --i;
            long long width = n - i, next = i > 0 ? d[i - 1] : 0, cost = width * (height - next);
            if (cost > steps) {
                height -= steps / width;
                long long lower = steps % width;
                sum = lower * (height - 1) * (height - 1) + (width - lower) * height * height;
                break;
            }
            steps -= cost;
            height = next;
        }
        for (int j = 0; j < i && height > 0; ++j) sum += static_cast<long long>(d[j]) * d[j];
        return sum;
    }
};
