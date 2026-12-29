#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class DeleteOperationTwoStrings {
public:
    int minDistance(const std::string& word1, const std::string& word2) {
        int m = std::ssize(word1), n = std::ssize(word2);
        std::vector<std::vector<int>> deletions(m + 1, std::vector<int>(n + 1));
        for (int i = 0; i <= m; ++i) {
            for (int j = 0; j <= n; ++j) {
                if (i == 0 || j == 0) deletions[i][j] = i + j;
                else if (word1[i - 1] == word2[j - 1]) deletions[i][j] = deletions[i - 1][j - 1];
                else deletions[i][j] = 1 + std::min(deletions[i - 1][j], deletions[i][j - 1]);
            }
        }
        return deletions[m][n];
    }
};
