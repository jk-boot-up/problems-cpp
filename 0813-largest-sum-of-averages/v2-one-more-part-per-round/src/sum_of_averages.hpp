#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SumOfAverages {
public:
    double largestSumOfAverages(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<int> prefix(n + 1);
        std::vector<double> best(n + 1);
        for (int i = 1; i <= n; ++i) {
            prefix[i] = prefix[i - 1] + nums[i - 1];
            best[i] = static_cast<double>(prefix[i]) / i;
        }
        for (int parts = 2; parts <= k; ++parts)
            for (int i = n; i >= parts; --i)
                for (int j = parts - 1; j < i; ++j)
                    best[i] = std::max(best[i], best[j] + static_cast<double>(prefix[i] - prefix[j]) / (i - j));
        return best[n];
    }
};
