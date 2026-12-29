#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class SplitArrayLargestSum {
public:
    int splitArray(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<long long> prefix(n + 1);
        for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + nums[i];
        std::vector<std::vector<long long>> best(k + 1, std::vector<long long>(n + 1, LLONG_MAX));
        best[0][0] = 0;
        for (int j = 1; j <= k; ++j)
            for (int i = 1; i <= n; ++i)
                for (int p = j - 1; p < i; ++p)
                    if (best[j - 1][p] != LLONG_MAX)
                        best[j][i] = std::min(best[j][i], std::max(best[j - 1][p], prefix[i] - prefix[p]));
        return static_cast<int>(best[k][n]);
    }
};
