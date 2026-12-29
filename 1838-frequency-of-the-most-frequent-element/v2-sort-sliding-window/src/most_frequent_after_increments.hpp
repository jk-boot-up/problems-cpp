#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MostFrequentAfterIncrements {
public:
    int maxFrequency(const std::vector<int>& nums, int k) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        long long sum = 0;
        int lo = 0, best = 0;
        for (int hi = 0; hi < std::ssize(a); ++hi) {
            sum += a[hi];
            while (static_cast<long long>(a[hi]) * (hi - lo + 1) - sum > k) sum -= a[lo++];
            best = std::max(best, hi - lo + 1);
        }
        return best;
    }
};
