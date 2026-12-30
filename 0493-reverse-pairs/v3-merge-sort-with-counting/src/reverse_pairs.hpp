#pragma once

#include <algorithm>
#include <numeric>
#include <vector>

class ReversePairs {
public:
    int reversePairs(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::vector<int> buffer(nums.size());
        return sort(a, buffer, 0, static_cast<int>(nums.size()));
    }

private:
    int sort(std::vector<int>& a, std::vector<int>& buffer, int from, int to) {
        if (to - from < 2) return 0;
        int mid = std::midpoint(from, to);
        int pairs = sort(a, buffer, from, mid) + sort(a, buffer, mid, to);
        for (int i = from, j = mid; i < mid; ++i) {
            while (j < to && a[i] > 2LL * a[j]) ++j;
            pairs += j - mid;
        }
        for (int k = from, i = from, j = mid; k < to; ++k)
            buffer[k] = j == to || (i < mid && a[i] <= a[j]) ? a[i++] : a[j++];
        std::copy_n(buffer.begin() + from, to - from, a.begin() + from);
        return pairs;
    }
};
