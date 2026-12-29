#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RussianDollEnvelopes {
public:
    int maxEnvelopes(const std::vector<std::vector<int>>& envelopes) {
        std::vector<std::vector<int>> e = envelopes;
        std::stable_sort(e.begin(), e.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<int> dp(e.size());
        int best = 0;
        for (int i = 0; i < std::ssize(e); ++i) {
            for (int j = 0; j < i; ++j)
                if (e[j][0] < e[i][0] && e[j][1] < e[i][1]) dp[i] = std::max(dp[i], dp[j]);
            best = std::max(best, ++dp[i]);
        }
        return best;
    }
};
