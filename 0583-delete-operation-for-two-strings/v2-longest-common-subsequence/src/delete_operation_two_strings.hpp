#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class DeleteOperationTwoStrings {
public:
    int minDistance(const std::string& word1, const std::string& word2) {
        int m = std::ssize(word1), n = std::ssize(word2);
        std::vector<int> dp(n + 1);
        for (int i = 1; i <= m; ++i) {
            int diag = 0;
            for (int j = 1; j <= n; ++j) {
                int up = dp[j];
                dp[j] = word1[i - 1] == word2[j - 1] ? diag + 1 : std::max(dp[j], dp[j - 1]);
                diag = up;
            }
        }
        return m + n - 2 * dp[n];
    }
};
