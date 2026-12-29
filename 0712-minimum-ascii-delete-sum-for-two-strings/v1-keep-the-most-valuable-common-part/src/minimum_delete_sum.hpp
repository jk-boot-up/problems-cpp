#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <string>
#include <vector>

class MinimumDeleteSum {
public:
    int minimumDeleteSum(const std::string& s1, const std::string& s2) {
        int m = std::ssize(s1), n = std::ssize(s2);
        std::vector<std::vector<int>> keep(m + 1, std::vector<int>(n + 1));
        for (int i = 1; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                keep[i][j] = std::max(keep[i - 1][j], keep[i][j - 1]);
                if (s1[i - 1] == s2[j - 1]) keep[i][j] = std::max(keep[i][j], keep[i - 1][j - 1] + s1[i - 1]);
            }
        }
        return std::accumulate(s1.begin(), s1.end(), 0) + std::accumulate(s2.begin(), s2.end(), 0) - 2 * keep[m][n];
    }
};
