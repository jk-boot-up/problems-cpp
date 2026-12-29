#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class NumSubseqSumCondition {
    static constexpr int MOD = 1'000'000'007;

public:
    int numSubseq(const std::vector<int>& nums, int target) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int n = std::ssize(a);
        std::vector<int> pow(n);
        pow[0] = 1;
        for (int i = 1; i < n; ++i) pow[i] = pow[i - 1] * 2 % MOD;
        int lo = 0, hi = n - 1;
        long long count = 0;
        while (lo <= hi) {
            if (a[lo] + a[hi] <= target) count = (count + pow[hi - lo++]) % MOD;
            else --hi;
        }
        return static_cast<int>(count);
    }
};
