#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class ReversePairs {
public:
    int reversePairs(const std::vector<int>& nums) {
        int n = std::ssize(nums), pairs = 0;
        std::vector<int> sorted = nums;
        std::vector<int> tree(n + 1);
        std::sort(sorted.begin(), sorted.end());
        for (int j = 0; j < n; ++j) {
            pairs += j - sum(tree, firstAbove(sorted, 2LL * nums[j]));
            for (int i = firstAbove(sorted, nums[j] - 1LL) + 1; i <= n; i += i & -i) ++tree[i];
        }
        return pairs;
    }

private:
    /** The number of values that are at most x. */
    int firstAbove(const std::vector<int>& sorted, long long x) {
        int lo = 0, hi = std::ssize(sorted);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (sorted[mid] > x) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    int sum(const std::vector<int>& tree, int i) {
        int s = 0;
        for (; i > 0; i -= i & -i) s += tree[i];
        return s;
    }
};
