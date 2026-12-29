#pragma once

#include <algorithm>
#include <bit>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

class MinimumPartitionDifference {
public:
    int minimumDifference(const std::vector<int>& nums) {
        int n = std::ssize(nums) / 2, total = 0;
        for (int x : nums) total += x;
        std::vector<std::vector<int>> left = sums(nums, 0, n);
        std::vector<std::vector<int>> right = sums(nums, n, n);
        int best = INT_MAX;
        for (int k = 0; k <= n; ++k) {
            std::vector<int>& a = left[k];
            std::vector<int>& b = right[n - k];
            std::sort(a.begin(), a.end());
            std::sort(b.begin(), b.end());
            for (int i = 0, j = std::ssize(b) - 1; i < std::ssize(a) && j >= 0;) {
                int diff = 2 * (a[i] + b[j]) - total;
                best = std::min(best, std::abs(diff));
                if (diff < 0) ++i;
                else --j;
            }
        }
        return best;
    }

private:
    std::vector<std::vector<int>> sums(const std::vector<int>& nums, int from, int n) {
        std::vector<std::vector<int>> bySize(n + 1);
        std::vector<int> sum(1 << n);
        bySize.front().push_back(0);
        for (int mask = 1; mask < 1 << n; ++mask) {
            sum[mask] = sum[mask & (mask - 1)] + nums[from + std::countr_zero(static_cast<unsigned>(mask))];
            bySize[std::popcount(static_cast<unsigned>(mask))].push_back(sum[mask]);
        }
        return bySize;
    }
};
