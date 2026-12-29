#pragma once

#include <iterator>
#include <vector>

class ThreeSubarrays {
public:
    std::vector<int> maxSumOfThreeSubarrays(const std::vector<int>& nums, int k) {
        int w = std::ssize(nums) - k + 1, sum = 0;
        std::vector<int> sums(w), left(w), right(w);
        for (int i = 0; i < std::ssize(nums); ++i) {
            sum += nums[i];
            if (i >= k) sum -= nums[i - k];
            if (i >= k - 1) sums[i - k + 1] = sum;
        }
        for (int i = 1; i < w; ++i) left[i] = sums[i] > sums[left[i - 1]] ? i : left[i - 1];
        right[w - 1] = w - 1;
        for (int i = w - 2; i >= 0; --i) right[i] = sums[i] >= sums[right[i + 1]] ? i : right[i + 1];
        std::vector<int> best;
        int most = 0;
        for (int m = k; m + k < w; ++m) {
            int l = left[m - k], r = right[m + k], total = sums[l] + sums[m] + sums[r];
            if (total <= most) continue;
            most = total;
            best = {l, m, r};
        }
        return best;
    }
};
