#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class EditDistance {
public:
    int minDistance(const std::string& word1, const std::string& word2) {
        int m = std::ssize(word1), n = std::ssize(word2);
        std::vector<std::vector<int>> d(m + 1, std::vector<int>(n + 1));
        for (int i = 0; i <= m; ++i) d[i][0] = i;
        for (int j = 0; j <= n; ++j) d[0][j] = j;
        for (int i = 1; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                if (word1[i - 1] == word2[j - 1]) d[i][j] = d[i - 1][j - 1];
                else d[i][j] = 1 + std::min(d[i - 1][j - 1], std::min(d[i - 1][j], d[i][j - 1]));
            }
        }
        return d[m][n];
    }
};
