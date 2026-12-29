#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class EqualDigitSum {
public:
    int maximumSum(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = -1;
        std::vector<int> sum(n);
        for (int i = 0; i < n; ++i) {
            for (int rest = nums[i]; rest > 0; rest /= 10) sum[i] += rest % 10;
            for (int j = 0; j < i; ++j)
                if (sum[i] == sum[j]) best = std::max(best, nums[i] + nums[j]);
        }
        return best;
    }
};
